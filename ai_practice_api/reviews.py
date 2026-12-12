"""Review storage for a single Uvicorn worker and a mounted Railway volume."""
import asyncio
import datetime
import hashlib
import json
import os
import secrets
import sqlite3
import time
from contextlib import closing, contextmanager

from fastapi import HTTPException
from google.auth import exceptions
from google.auth.transport.requests import Request
from google.oauth2 import id_token

CLIENT = os.getenv("GOOGLE_CLIENT_ID", "").strip()
DATABASE = os.path.join(os.getenv("RAILWAY_VOLUME_MOUNT_PATH", "."), "reviews.sqlite3")
DAILY = 100
GUEST_DAILY = 10
pending = set()
logins = {}
attempts = {}


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def today():
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


@contextmanager
def db():
    with closing(sqlite3.connect(DATABASE, timeout=3)) as conn, conn:
        yield conn


def init():
    with db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS interview_seen(candidate TEXT, fingerprint TEXT,
            topic TEXT, created INTEGER, PRIMARY KEY(candidate,fingerprint));
        CREATE INDEX IF NOT EXISTS seen_expiry ON interview_seen(created);
        CREATE TABLE IF NOT EXISTS usage(day TEXT, owner TEXT, calls INTEGER,
            PRIMARY KEY(day,owner));
        CREATE TABLE IF NOT EXISTS reviews(owner TEXT, fingerprint TEXT,
            created INTEGER, title TEXT, language TEXT, code TEXT, tests TEXT, result TEXT,
            PRIMARY KEY(owner,fingerprint));
        CREATE INDEX IF NOT EXISTS by_date ON reviews(owner,created DESC);
        """)
    prune()


def prune():
    with db() as con:
        con.execute("DELETE FROM interview_seen WHERE created < ?", (int(time.time()) - 90*86400,))
        con.execute("DELETE FROM reviews WHERE created < ?", (int(time.time()) - 30*86400,))
        con.execute("DELETE FROM usage WHERE day < date('now','-1 day')")


def daily_limit(owner):
    if owner.startswith("guest:"):
        return GUEST_DAILY
    return 3 if owner == "invite" else DAILY


def remaining(con, owner, day):
    row = con.execute("SELECT calls FROM usage WHERE day=? AND owner=?", (day, owner)).fetchone()
    return max(0, daily_limit(owner) - (row[0] if row else 0))


def reserve_global(limit):
    with db() as con:
        cur = con.execute("""INSERT INTO usage VALUES(?, 'global', 1)
            ON CONFLICT(day,owner) DO UPDATE SET calls=calls+1 WHERE calls < ?""", (today(), limit))
        if not cur.rowcount:
            raise HTTPException(429, "The site has reached its daily AI limit. Try again after 00:00 UTC.")


def client_ip(request):
    if os.getenv("RAILWAY_ENVIRONMENT_ID") and request.headers.get("x-real-ip"):
        return request.headers["x-real-ip"]
    return request.client.host if request.client else "unknown"


def throttle(request):
    now = time.monotonic()
    ip = client_ip(request)
    for key in list(attempts):
        if now - attempts[key][0] > 60:
            del attempts[key]
    start, n = attempts.get(ip, (now, 0))
    if n >= 30 or (ip not in attempts and len(attempts) >= 5000):
        raise HTTPException(429, "Too many requests. Please wait a minute.")
    attempts[ip] = start, n + 1


async def google_owner(credential):
    if not CLIENT:
        raise HTTPException(503, "Google sign-in is unavailable.")
    try:
        info = await asyncio.wait_for(asyncio.to_thread(
            id_token.verify_oauth2_token, credential, Request(), CLIENT), 12)
    except (ValueError, exceptions.GoogleAuthError, asyncio.TimeoutError):
        raise HTTPException(401, "Google sign-in failed. Please try again.")
    if not info.get("sub") or info.get("aud") != CLIENT:
        raise HTTPException(401, "Invalid Google account.")
    return "google:" + digest(info["sub"])


def issue(owner):
    now = time.time()
    for key in list(logins):
        if logins[key][1] <= now:
            del logins[key]
    if len(logins) >= 5000:
        raise HTTPException(503, "Too many active sessions.")
    token = secrets.token_urlsafe(32)
    logins[digest(token)] = (owner, now + 3600)
    return token


def user(request):
    token = request.headers.get("authorization", "")
    if token.startswith("Bearer "):
        session = logins.get(digest(token[7:]))
        if session and session[1] > time.time():
            return session[0]
    raise HTTPException(401, "Session expired. Sign in again.")


def quota(owner):
    return "invite" if owner.startswith("invite:") else owner


def history(owner):
    with db() as con:
        rows = con.execute("""SELECT fingerprint,created,title,language,result FROM reviews
            WHERE owner=? ORDER BY created DESC,rowid DESC LIMIT 50""", (owner,))
        return {"remaining": remaining(con, quota(owner), today()), "limit": daily_limit(quota(owner)),
                "kind": owner.split(":")[0],
                "items": [dict(id=k, created=t, title=p, language=l, total=json.loads(r)["total"])
                          for k,t,p,l,r in rows]}


def detail(owner, key):
    with db() as con:
        row = con.execute("SELECT code,tests,result FROM reviews WHERE owner=? AND fingerprint=?",
                          (owner, key)).fetchone()
    if not row:
        raise HTTPException(404, "Review no longer available.")
    return dict(code=row[0], tests=row[1], review=json.loads(row[2]))


async def evaluate(owner, submitted, title, version, generate):
    key = digest(json.dumps([version, submitted], sort_keys=True))
    day, account = today(), quota(owner)
    with db() as con:
        row = con.execute("SELECT result FROM reviews WHERE owner=? AND fingerprint=?",
                          (owner,key)).fetchone()
        left = remaining(con, account, day)
        if row:
            return dict(json.loads(row[0]), cached=True, remaining=left)
    # No await between quota checks and reservation. One worker, one event loop.
    if (account,key) in pending:
        raise HTTPException(409, "This review is already running.")
    if left <= sum(a == account for a,_ in pending):
        raise HTTPException(429, f"All {daily_limit(account)} reviews used or pending. Daily allowance resets at 00:00 UTC.")
    pending.add((account,key))
    try:
        review = await generate(submitted)
        with db() as con:
            con.execute("""INSERT INTO usage VALUES(?,?,1)
                ON CONFLICT(day,owner) DO UPDATE SET calls=calls+1""", (day,account))
            if account.startswith("guest:"):
                return dict(review, cached=False, remaining=remaining(con, account, today()))
            con.execute("INSERT INTO reviews VALUES(?,?,?,?,?,?,?,?)",
                        (owner,key,int(time.time()),title,submitted["language"],submitted["code"],
                         submitted["test_observation"],json.dumps(review)))
            con.execute("""DELETE FROM reviews WHERE rowid IN
                (SELECT rowid FROM reviews WHERE owner=? ORDER BY created DESC,rowid DESC LIMIT -1 OFFSET 50)""",
                (owner,))
            return dict(review, cached=False, remaining=remaining(con,account,today()))
    finally:
        pending.discard((account,key))
