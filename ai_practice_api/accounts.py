"""Account credentials and per-account progress, using the existing SQLite volume."""
import asyncio
import re
import secrets
import time

from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from email_validator import EmailNotValidError, validate_email
from fastapi import HTTPException, Request

import reviews

hasher = PasswordHasher(time_cost=3, memory_cost=32768, parallelism=1)
dummy = hasher.hash(secrets.token_urlsafe(32))
hash_slots = asyncio.Semaphore(2)
attempts = {}
valid_id = re.compile(r"[a-zA-Z0-9_-]+/[a-zA-Z0-9_.-]{1,280}")


def init():
    with reviews.db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS accounts(
            login TEXT PRIMARY KEY, owner TEXT UNIQUE, password_hash TEXT, recovery_hash TEXT);
        CREATE TABLE IF NOT EXISTS completed(
            owner TEXT, item TEXT, PRIMARY KEY(owner,item));
        CREATE TABLE IF NOT EXISTS rank_hidden(owner TEXT PRIMARY KEY);
        CREATE TABLE IF NOT EXISTS mock_best(owner TEXT PRIMARY KEY, score INTEGER CHECK(score BETWEEN 0 AND 100));
        CREATE TABLE IF NOT EXISTS review_dates(owner TEXT,item TEXT,day TEXT,PRIMARY KEY(owner,item));
        CREATE TABLE IF NOT EXISTS rank_opt_in(owner TEXT PRIMARY KEY);
        CREATE TABLE IF NOT EXISTS coding_points(
            owner TEXT, item TEXT, best INTEGER CHECK(best BETWEEN 0 AND 100), PRIMARY KEY(owner,item));
        CREATE TABLE IF NOT EXISTS practice_days(
            owner TEXT, day TEXT, item TEXT, PRIMARY KEY(owner,day,item));
        CREATE TABLE IF NOT EXISTS study_dates(
            owner TEXT, item TEXT, day TEXT, PRIMARY KEY(owner,item));
        CREATE TABLE IF NOT EXISTS study_profiles(owner TEXT PRIMARY KEY, alias TEXT COLLATE NOCASE UNIQUE);
        CREATE TABLE IF NOT EXISTS study_receipts(ref TEXT PRIMARY KEY, owner TEXT, issued INTEGER);
        CREATE INDEX IF NOT EXISTS study_receipt_owner ON study_receipts(owner);
        CREATE TABLE IF NOT EXISTS quizzes(owner TEXT PRIMARY KEY, best INTEGER);
        """)


def limit(key, maximum, duration):
    now = time.monotonic()
    for k in list(attempts):
        if attempts[k][0] <= now:
            del attempts[k]
    end, count = attempts.get(key, (now+duration, 0))
    if count >= maximum or len(attempts) >= 10000:
        raise HTTPException(429, "Too many attempts. Please try again later.")
    attempts[key] = end, count+1


def check_password(encoded, password):
    try:
        return hasher.verify(encoded, password)
    except VerificationError:
        return False


async def authenticate(request, data):
    reviews.throttle(request)
    action = data.get("action")
    if action not in ("register", "login", "recover"):
        raise HTTPException(400, "Choose a sign-in method.")
    try:
        email = validate_email(data.get("email", ""), check_deliverability=False,
                               allow_smtputf8=False).normalized.casefold()
    except (EmailNotValidError, TypeError, AttributeError):
        raise HTTPException(400, "Enter a valid email address.")
    password = data.get("password")
    if not isinstance(password, str) or not 15 <= len(password) <= 128 or len(password.strip()) < 1:
        raise HTTPException(400, "Use a password of 15 to 128 characters.")
    login = reviews.digest(email)
    ip = reviews.client_ip(request)
    limit("user:"+login, 12, 600)
    limit("ip:"+ip, 60, 600)
    if action == "register":
        limit("signup:"+ip, 5, 3600)
    fail = HTTPException(401, "Check your email and password or use your recovery code.")
    async with hash_slots:
        with reviews.db() as con:
            row = con.execute("SELECT owner,password_hash,recovery_hash FROM accounts WHERE login=?",
                              (login,)).fetchone()
        if action == "login":
            ok = await asyncio.to_thread(check_password, row[1] if row else dummy, password)
            if not row or not ok:
                raise fail
            with reviews.db() as con:
                if not con.execute("SELECT 1 FROM accounts WHERE login=? AND password_hash=?",
                                   (login,row[1])).fetchone():
                    raise fail
            return row[0], None
        if action == "recover":
            code = data.get("recovery")
            if not isinstance(code, str) or not row or not secrets.compare_digest(
                    row[2], reviews.digest(code.strip())):
                raise HTTPException(401, "Check your email and recovery code.")
        encoded = await asyncio.to_thread(hasher.hash, password)
        recovery = secrets.token_urlsafe(24)
        with reviews.db() as con:
            if action == "register":
                owner = "email:" + secrets.token_hex(20)
                inserted = con.execute("INSERT OR IGNORE INTO accounts VALUES(?,?,?,?)",
                                       (login,owner,encoded,reviews.digest(recovery)))
                if not inserted.rowcount:
                    raise HTTPException(409, "Unable to create account. Try signing in or recovering access.")
            else:
                owner = row[0]
                if not con.execute("""UPDATE accounts SET password_hash=?, recovery_hash=?
                    WHERE login=? AND recovery_hash=?""",
                    (encoded,reviews.digest(recovery),login,row[2])).rowcount:
                    raise fail
                con.execute("DELETE FROM login_sessions WHERE owner=?", (owner,))
        return owner, recovery


def save_mock(con, owner, score):
    if owner and owner.startswith(("email:", "google:")) and type(score) is int and 0 <= score <= 100:
        con.execute("""INSERT INTO mock_best VALUES(?,?) ON CONFLICT(owner)
                       DO UPDATE SET score=max(score,excluded.score)""", (owner,score))
        con.execute("INSERT OR IGNORE INTO practice_days VALUES(?,date('now'),'mock')",(owner,))


def progress(owner, data):
    if not owner.startswith(("google:", "email:")):
        raise HTTPException(403, "Sign in with an account to sync progress.")
    updates = data.get("items", {})
    best = data.get("best")
    activity = data.get("activity", [])
    if (not isinstance(activity, list) or len(activity)>256 or
            any(not isinstance(k,str) or not re.fullmatch(r"p/[a-z0-9_-]{1,180}|quiz",k) for k in activity)):
        raise HTTPException(400, "Invalid activity.")
    if (not isinstance(updates, dict) or len(updates)>5000 or
            any(not valid_id.fullmatch(k) or type(v) is not bool for k,v in updates.items()) or
            (best is not None and (type(best) is not int or not 0 <= best <= 10))):
        raise HTTPException(400, "Invalid progress update.")
    from datetime import date, timezone, datetime
    imported = data.get("importDates", {})
    if not isinstance(imported,dict) or len(imported)>5000:
        raise HTTPException(400,"Invalid dates.")
    today = datetime.now(timezone.utc).date()
    known = {}
    for item,day in imported.items():
        if updates.get(item) and isinstance(day,str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            try:
                if date(2026,1,1) <= date.fromisoformat(day) <= today:
                    known[item] = day
            except ValueError:
                pass
    with reviews.db() as con:
        con.executemany("INSERT OR IGNORE INTO study_dates VALUES(?,?,?)",
                        [(owner,k,day) for k,day in known.items()])
        con.executemany("""INSERT OR IGNORE INTO study_dates
                        SELECT ?,?,date('now') WHERE NOT EXISTS
                        (SELECT 1 FROM completed WHERE owner=? AND item=?)""",
                        [(owner,k,owner,k) for k,v in updates.items() if v and k not in imported])
        con.executemany("INSERT OR IGNORE INTO completed VALUES(?,?)",
                        [(owner,k) for k,v in updates.items() if v])
        con.executemany("DELETE FROM completed WHERE owner=? AND item=?",
                        [(owner,k) for k,v in updates.items() if not v])
        if best is not None:
            con.execute("""INSERT INTO quizzes VALUES(?,?) ON CONFLICT(owner)
                           DO UPDATE SET best=max(best,excluded.best)""", (owner,best))
        ids = [r[0] for r in con.execute("SELECT item FROM completed WHERE owner=? LIMIT 5001",(owner,))]
        if len(ids)>5000:
            raise HTTPException(400,"Progress limit exceeded.")
        score = con.execute("SELECT best FROM quizzes WHERE owner=?", (owner,)).fetchone()
        dates = dict(con.execute("SELECT item,day FROM study_dates WHERE owner=?",(owner,)))
        review_dates = dict(con.execute("SELECT item,day FROM review_dates WHERE owner=?", (owner,)))
        mock = con.execute("SELECT score FROM mock_best WHERE owner=?", (owner,)).fetchone()
        if activity:
            con.executemany("INSERT OR IGNORE INTO practice_days VALUES(?,date('now'),?)",
                            [(owner,k) for k in activity])
            con.execute("DELETE FROM practice_days WHERE owner=? AND day<date('now','-182 days')",(owner,))
        days = dict(con.execute("""SELECT day,count(*) FROM (
            SELECT day,item FROM study_dates WHERE owner=?
            UNION SELECT day,item FROM review_dates WHERE owner=?
            UNION SELECT day,item FROM practice_days WHERE owner=? AND day>=date('now','-182 days')
        ) GROUP BY day""",(owner,owner,owner)))
        ranked = bool(con.execute("SELECT 1 FROM rank_opt_in WHERE owner=?", (owner,)).fetchone())
        return dict(done=ids, dates=dates, reviewDates=review_dates, mockBest=mock[0] if mock else None, activity=days, ranked=ranked, best=score[0] if score else None, kind=owner.split(":")[0],
                    account=reviews.digest(owner))
