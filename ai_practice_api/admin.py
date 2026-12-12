"""Private interview analytics. No interview answers, resumes or contact details are recorded."""
import csv
import datetime
import hmac
import io
import os
import secrets
import time

from fastapi import APIRouter, HTTPException, Request, Query
from fastapi.responses import Response

import reviews
import accounts

router = APIRouter(prefix="/admin")
tokens = {}
TOKEN_TTL = 1800


def init():
    with reviews.db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS interview_activity(
            id TEXT PRIMARY KEY, user_key TEXT NOT NULL, started INTEGER NOT NULL,
            duration INTEGER NOT NULL, company TEXT NOT NULL, domain TEXT NOT NULL,
            status TEXT NOT NULL, ended INTEGER);
        CREATE INDEX IF NOT EXISTS interview_activity_date ON interview_activity(started);
        CREATE TABLE IF NOT EXISTS interview_analytics_meta(key TEXT PRIMARY KEY, value INTEGER);
        """)
        con.execute("INSERT OR IGNORE INTO interview_analytics_meta VALUES('tracking_since',?)", (int(time.time()),))
        # Sessions are in memory; a process restart interrupts them.
        con.execute("UPDATE interview_activity SET status='interrupted',ended=? WHERE status='active'", (int(time.time()),))
    prune()


def prune():
    with reviews.db() as con:
        con.execute("DELETE FROM interview_activity WHERE started < ?", (int(time.time()) - 90*86400,))


def record_start(token, owner, duration, company, domain):
    with reviews.db() as con:
        con.execute("INSERT INTO interview_activity VALUES(?,?,?,?,?,?,?,NULL)",
                    (reviews.digest("activity:"+token), reviews.digest("analytics:"+owner),
                     int(time.time()), duration, company, domain, "active"))


def record_end(con, token, status):
    con.execute("UPDATE interview_activity SET status=?,ended=? WHERE id=? AND status='active'",
                (status, int(time.time()), reviews.digest("activity:"+token)))


def require_admin(request):
    reviews.throttle(request)
    secret = os.getenv("ADMIN_ACCESS_TOKEN", "")
    if len(secret) < 32:
        raise HTTPException(503, "Admin access is not configured.")
    header = request.headers.get("authorization", "")
    session = tokens.get(reviews.digest(header[7:])) if header.startswith("Bearer ") else None
    if not session or session[0] <= time.monotonic() or not hmac.compare_digest(session[1], reviews.digest(secret)):
        raise HTTPException(401, "Admin sign-in required or session expired.")


@router.post("/login")
async def login(request: Request):
    reviews.throttle(request)
    accounts.limit("admin-login:global", 30, 600)
    accounts.limit("admin-login:" + reviews.client_ip(request), 5, 600)
    secret = os.getenv("ADMIN_ACCESS_TOKEN", "")
    if len(secret) < 32:
        raise HTTPException(503, "Admin access is not configured.")
    raw = bytearray()
    async for chunk in request.stream():
        raw.extend(chunk)
        if len(raw) > 2048:
            raise HTTPException(413, "Request too large.")
    import json
    try:
        supplied = json.loads(raw).get("password", "")
    except (ValueError, AttributeError, TypeError):
        supplied = ""
    if not isinstance(supplied, str) or not hmac.compare_digest(supplied.encode(), secret.encode()):
        raise HTTPException(401, "Invalid admin credential.")
    now = time.monotonic()
    for key in list(tokens):
        if tokens[key][0] <= now:
            del tokens[key]
    if len(tokens) >= 30:
        raise HTTPException(429, "Too many admin sessions.")
    token = secrets.token_urlsafe(32)
    tokens[reviews.digest(token)] = (now+TOKEN_TTL, reviews.digest(secret))
    return {"token": token, "expires_in": TOKEN_TTL}


@router.post("/logout")
async def logout(request: Request):
    require_admin(request)
    tokens.pop(reviews.digest(request.headers["authorization"][7:]), None)
    return {"ok": True}


def period(days):
    now = datetime.datetime.now(datetime.timezone.utc)
    today = int(now.replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
    return today - (days-1)*86400, today


def feedback_filter(days, rating, duration):
    since, _ = period(days)
    terms = ["submitted IS NOT NULL", "submitted >= ?"]
    args = [since]
    if rating:
        terms.append("rating=?")
        args.append(rating)
    if duration:
        terms.append("duration=?")
        args.append(duration)
    return " AND ".join(terms), args


def safe_cell(value):
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")) else value


@router.get("/dashboard")
async def dashboard(request: Request, days: int = Query(30, ge=1, le=90),
                    rating: int = Query(0, ge=0, le=5), duration: int = Query(0, ge=0, le=60),
                    offset: int = Query(0, ge=0, le=100000)):
    require_admin(request)
    since, today = period(days)
    where, args = feedback_filter(days, rating, duration)
    with reviews.db() as con:
        count = con.execute("SELECT COUNT(*) FROM interview_feedback WHERE "+where, args).fetchone()[0]
        rows = con.execute("SELECT submitted,duration,rating,comment FROM interview_feedback WHERE "+where+
                           " ORDER BY submitted DESC, receipt DESC LIMIT 50 OFFSET ?", (*args, offset)).fetchall()
        feedback = con.execute("SELECT COUNT(*),AVG(rating) FROM interview_feedback WHERE submitted>=?", (since,)).fetchone()
        ratings = dict(con.execute("SELECT rating,COUNT(*) FROM interview_feedback WHERE submitted>=? GROUP BY rating", (since,)))
        status = dict(con.execute("SELECT status,COUNT(*) FROM interview_activity WHERE started>=? GROUP BY status", (since,)))
        def total(sql, params=()):
            return con.execute(sql, params).fetchone()[0]
        def top(column):
            return [dict(name=k,count=v) for k,v in con.execute(
                f"SELECT {column},COUNT(*) n FROM interview_activity WHERE started>=? GROUP BY {column} ORDER BY n DESC,{column} LIMIT 10", (since,))]
        stats = dict(started=sum(status.values()), completed=status.get("completed",0),
                     active=status.get("active",0), discarded=status.get("discarded",0),
                     expired=status.get("expired",0), interrupted=status.get("interrupted",0),
                     today=total("SELECT COUNT(*) FROM interview_activity WHERE started>=?",(today,)),
                     active_users_today=total("SELECT COUNT(DISTINCT user_key) FROM interview_activity WHERE started>=?",(today,)),
                     unique_users=total("SELECT COUNT(DISTINCT user_key) FROM interview_activity WHERE started>=?",(since,)),
                     email_accounts=total("SELECT COUNT(*) FROM accounts"),
                     feedback_count=feedback[0], average_rating=round(feedback[1],2) if feedback[1] is not None else None,
                     ai_calls_today=total("SELECT COALESCE(SUM(calls),0) FROM usage WHERE day=? AND owner='global'",(reviews.today(),)),
                     tracking_since=total("SELECT value FROM interview_analytics_meta WHERE key='tracking_since'"))
        daily = [dict(day=k,started=v) for k,v in con.execute(
            "SELECT date(started,'unixepoch'),COUNT(*) FROM interview_activity WHERE started>=? GROUP BY 1 ORDER BY 1", (since,))]
        companies, domains, durations = top("company"), top("domain"), top("duration")
    return {"stats":stats,"ratings":[{"rating":i,"count":ratings.get(i,0)} for i in range(5,0,-1)],
            "daily":daily,"companies":companies,"domains":domains,"durations":durations,"total":count,
            "items":[dict(submitted=t,duration=d,rating=r,comment=c or "") for t,d,r,c in rows]}


@router.get("/feedback.csv")
async def export_feedback(request: Request, days: int = Query(30, ge=1, le=90),
                          rating: int = Query(0, ge=0, le=5), duration: int = Query(0, ge=0, le=60)):
    require_admin(request)
    where,args = feedback_filter(days,rating,duration)
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["submitted_utc","duration_minutes","rating","comment"])
    with reviews.db() as con:
        for t,d,r,c in con.execute("SELECT submitted,duration,rating,comment FROM interview_feedback WHERE "+where+" ORDER BY submitted DESC",args):
            writer.writerow([datetime.datetime.fromtimestamp(t,datetime.timezone.utc).isoformat(),d,r,safe_cell(c or "")])
    return Response(out.getvalue(), media_type="text/csv", headers={"Content-Disposition":'attachment; filename="interview-feedback.csv"'})
