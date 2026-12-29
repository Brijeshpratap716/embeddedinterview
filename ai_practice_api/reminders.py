"""Private reminder subscriptions. This module never sends mail."""
import csv
import datetime
import io
import secrets
import time

from fastapi import HTTPException, Request
from fastapi.responses import HTMLResponse, Response
from email_validator import EmailNotValidError, validate_email

import accounts
import admin
import community
import reviews

LINK = "https://embeddedinterview-production.up.railway.app/reminders#"
WEEK = 7 * 86400


def init():
    with reviews.db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS directory_activity(
            owner TEXT PRIMARY KEY, registered INTEGER, last_active INTEGER);
        CREATE TABLE IF NOT EXISTS reminder_contacts(
            owner TEXT PRIMARY KEY, email TEXT NOT NULL, name TEXT NOT NULL,
            requested INTEGER NOT NULL, confirmed INTEGER, source TEXT NOT NULL,
            code TEXT UNIQUE NOT NULL);
        CREATE UNIQUE INDEX IF NOT EXISTS confirmed_address
            ON reminder_contacts(email COLLATE NOCASE) WHERE confirmed IS NOT NULL;
        """)
    prune()


def prune():
    with reviews.db() as con:
        con.execute("DELETE FROM reminder_contacts WHERE confirmed IS NULL AND requested<=?",
                    (int(time.time()) - WEEK,))


def touch(owner, registered=False):
    if owner.startswith(("email:", "google:")):
        now = int(time.time())
        with reviews.db() as con:
            con.execute("""INSERT INTO directory_activity VALUES(?,?,?)
                ON CONFLICT(owner) DO UPDATE SET last_active=excluded.last_active
                WHERE last_active < excluded.last_active-60""", (owner, now if registered else None, now))


def signup(owner, email, name, google=False):
    try:
        address = validate_email(email, check_deliverability=False, allow_smtputf8=False).normalized
    except (EmailNotValidError, TypeError, AttributeError):
        raise HTTPException(400, "Enter a valid email address.")
    if not isinstance(name, str) or len(name)>100 or (name and not name.isprintable()):
        raise HTTPException(400, "Enter a shorter name or leave it blank.")
    now = int(time.time())
    with reviews.db() as con:
        # A pending request cannot overwrite a confirmed subscription.
        con.execute("BEGIN IMMEDIATE")
        if con.execute("SELECT 1 FROM reminder_contacts WHERE owner=? AND confirmed IS NOT NULL", (owner,)).fetchone():
            return
        if google and con.execute("SELECT 1 FROM reminder_contacts WHERE email=? COLLATE NOCASE AND confirmed IS NOT NULL", (address,)).fetchone():
            raise HTTPException(409, "Check reminder settings on your other account.")
        con.execute("DELETE FROM reminder_contacts WHERE owner=?", (owner,))
        con.execute("INSERT INTO reminder_contacts VALUES(?,?,?,?,?,?,?)",
                    (owner,address,name.strip(),now,now if google else None,
                     "Google" if google else "Email",secrets.token_urlsafe(32)))


def status(owner):
    with reviews.db() as con:
        row = con.execute("SELECT confirmed FROM reminder_contacts WHERE owner=?", (owner,)).fetchone()
    return {"status": ("Subscribed" if row[0] else "Pending confirmation") if row else "Off"}


def stamp(value):
    return datetime.datetime.fromtimestamp(value, datetime.timezone.utc).isoformat() if value else ""


def directory(catalog):
    coding, theory, _ = catalog
    with reviews.db() as con:
        counts = {}
        for user,item in con.execute("SELECT owner,item FROM completed"):
            row = counts.setdefault(user,[0,0])
            row[0] += item in coding
            row[1] += item in theory
        result = []
        for user,registered,last,email,name,requested,confirmed,source,code in con.execute("""
                WITH users AS (SELECT owner FROM accounts UNION SELECT owner FROM completed
                  UNION SELECT owner FROM login_sessions UNION SELECT owner FROM study_profiles
                  UNION SELECT owner FROM directory_activity UNION SELECT owner FROM reminder_contacts
                  UNION SELECT owner FROM reviews UNION SELECT owner FROM quizzes)
                SELECT u.owner,d.registered,d.last_active,c.email,c.name,c.requested,c.confirmed,c.source,c.code
                FROM users u LEFT JOIN directory_activity d ON d.owner=u.owner
                LEFT JOIN reminder_contacts c ON c.owner=u.owner
                WHERE u.owner LIKE 'email:%' OR u.owner LIKE 'google:%'
                ORDER BY c.confirmed DESC,c.requested DESC,d.last_active DESC,u.owner"""):
            solved,read = counts.get(user,(0,0))
            result.append(dict(name=name or "",email=email or "",account=user.split(":")[0],
                        registered=stamp(registered),last_active=stamp(last),coding=solved,theory=read,
                        status=("Subscribed" if confirmed else "Pending confirmation") if email else "Off",
                        requested=stamp(requested),confirmed=stamp(confirmed),source=source or "",
                        link=LINK+("stop/" if confirmed else "confirm/")+code if code and not confirmed else ""))
    return result


def install(app, body):
    @app.post("/account/reminders")
    async def preferences(request: Request):
        owner = community.member(request)
        data = await body(request, 2048)
        action = data.get("action")
        if action == "subscribe" and data.get("consent") is True:
            accounts.limit("reminders:"+owner, 5, 3600)
            signup(owner, data.get("email",""), data.get("name",""))
        elif action == "stop":
            with reviews.db() as con:
                con.execute("DELETE FROM reminder_contacts WHERE owner=?", (owner,))
        elif action != "status":
            raise HTTPException(400, "Please confirm your preference.")
        return status(owner)

    @app.get("/admin/directory")
    async def contacts(request: Request):
        admin.require_admin(request)
        return {"users": directory(await community.catalog())}

    @app.get("/admin/reminders.csv")
    async def download(request: Request):
        admin.require_admin(request)
        out = io.StringIO()
        writer = csv.writer(out)
        writer.writerow(["email","name","confirmed_utc","unsubscribe_url"])
        with reviews.db() as con:
            for email,name,confirmed,code in con.execute("""SELECT email,name,confirmed,code
                    FROM reminder_contacts WHERE confirmed IS NOT NULL ORDER BY confirmed DESC"""):
                writer.writerow([admin.safe_cell(email),admin.safe_cell(name),stamp(confirmed),LINK+"stop/"+code])
        return Response(out.getvalue(), media_type="text/csv",headers={"Content-Disposition":'attachment; filename="subscribers.csv"'})

    @app.get("/reminders")
    async def landing():
        return HTMLResponse(PAGE,headers={"Referrer-Policy":"no-referrer","X-Frame-Options":"DENY",
            "Content-Security-Policy":"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'"})

    @app.post("/reminders")
    async def change(request: Request):
        reviews.throttle(request)
        data = await body(request,512)
        code = data.get("code")
        if not isinstance(code,str) or len(code)!=43:
            raise HTTPException(400, "Invalid link.")
        with reviews.db() as con:
            con.execute("BEGIN IMMEDIATE")
            if data.get("action") == "stop":
                con.execute("DELETE FROM reminder_contacts WHERE code=?", (code,))
                return {"message":"Unsubscribed or already removed. No further action is needed."}
            now = int(time.time())
            row = con.execute("""SELECT email FROM reminder_contacts WHERE code=? AND confirmed IS NULL
                                 AND requested>?""",(code,now-WEEK)).fetchone()
            if data.get("action")!="confirm" or not row:
                raise HTTPException(400,"This link has expired or was already used.")
            if con.execute("SELECT 1 FROM reminder_contacts WHERE email=? COLLATE NOCASE AND confirmed IS NOT NULL",row).fetchone():
                con.execute("DELETE FROM reminder_contacts WHERE code=?",(code,))
            else:
                con.execute("UPDATE reminder_contacts SET confirmed=?,code=? WHERE code=?",
                            (now,secrets.token_urlsafe(32),code))
        return {"message":"Your email is subscribed to practice reminders."}


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Practice reminders | EmbeddedInterview</title>
<style>body{font:17px/1.6 system-ui;color:#162c39;background:#f6faf9;margin:10vh auto;padding:24px;max-width:520px}button{background:#006658;color:white;border:0;border-radius:9px;padding:14px;font:inherit;cursor:pointer}a{color:#006658}</style>
<b>EmbeddedInterview</b><h1>Practice reminders</h1><p id="msg" role="status"></p>
<button id="go" hidden></button> <p><a href="https://embeddedinterview.com/">Return to EmbeddedInterview</a></p>
<script>
const [action,code]=location.hash.slice(1).split("/"), go=document.querySelector("#go"), msg=document.querySelector("#msg");
history.replaceState(null,"",location.pathname);
if(["confirm","stop"].includes(action)&&code?.length===43){
 go.hidden=false;
 go.textContent=action==="confirm"?"Confirm subscription":"Unsubscribe";
 msg.textContent=action==="confirm"?"Confirm that you requested occasional email reminders to return to EmbeddedInterview. If you did not sign up, ignore this link.":"Stop practice emails and remove your contact details.";
 go.onclick=async()=>{go.disabled=true;try{
 const r=await fetch("/reminders",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({action,code})});
 const data=await r.json();msg.textContent=data.message||data.detail;go.hidden=true;
 }catch{go.disabled=false;msg.textContent="Try again."}};
}else msg.textContent="Open the full link from your email.";
</script></html>"""
