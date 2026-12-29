"""Public opt-in leaderboards. Only published catalog entries earn credit."""
import asyncio
import re
import secrets
import time
import sqlite3
import httpx
from fastapi import Request, HTTPException
import accounts
import reviews

cache = {}
lock = asyncio.Lock()


async def catalog():
    async with lock:
        if time.monotonic() >= cache.get("until", 0):
            try:
                async with httpx.AsyncClient(timeout=6) as client:
                    r = await client.get("https://embeddedinterview.com/static/study-catalog.json")
                    r.raise_for_status()
                    data = r.json()
                    cache["data"] = (set(data["coding"]), set(data["articles"]), data["posts"])
                    cache["until"] = time.monotonic() + 180
            except (httpx.HTTPError, ValueError, KeyError, TypeError):
                cache["until"] = time.monotonic() + 20
        if "data" not in cache:
            raise HTTPException(503, "The practice catalog is updating. Try again shortly.")
        return cache["data"]


def member(request):
    owner = reviews.user(request)
    if not owner.startswith(("google:", "email:")):
        raise HTTPException(403, "Sign in with an account.")
    accounts.limit("study:" + owner, 60, 60)
    return owner


def results(owner, content):
    coding, articles, posts = content
    totals = {"coding": {}, "articles": {}, "forum": {}}
    mine = []
    with reviews.db() as con:
        profiles = dict(con.execute("SELECT owner,alias FROM study_profiles"))
        for who, item in con.execute("""SELECT c.owner,c.item FROM completed c
            LEFT JOIN study_profiles p ON p.owner=c.owner
            WHERE (p.owner IS NOT NULL OR c.owner=?) AND (c.item LIKE 'p/%' OR c.item LIKE 'article/%')""", (owner,)):
            key = "coding" if item in coding else "articles" if item in articles else None
            if key:
                totals[key][who] = totals[key].get(who, 0) + 1
        for ref, who in con.execute("SELECT ref,owner FROM study_receipts"):
            if ref in posts:
                totals["forum"][who] = totals["forum"].get(who, 0) + 1
                if who == owner:
                    mine.append(ref)
    boards = {}
    for key, scores in totals.items():
        ordered = sorted((w for w in scores if w in profiles), key=lambda w: (-scores[w], profiles[w].casefold()))
        ranks = {}
        for n, w in enumerate(ordered, 1):
            ranks.setdefault(scores[w], n)
        boards[key] = dict(top=[dict(name=profiles[w], score=scores[w], rank=ranks[scores[w]]) for w in ordered[:20]],
                           rank=ranks.get(scores.get(owner)) if owner in profiles else None, score=scores.get(owner, 0))
    return dict(boards=boards, alias=profiles.get(owner, ""), posts=mine, published={k: posts[k] for k in mine})


def install(app, body):
    @app.post("/study/rankings")
    async def rankings(request: Request):
        owner = member(request) if request.headers.get("authorization") else None
        return results(owner, await catalog())

    @app.post("/study/profile")
    async def profile(request: Request):
        owner = member(request)
        alias = (await body(request, 512)).get("alias")
        if not isinstance(alias, str) or (alias and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._-]{1,29}", alias)):
            raise HTTPException(400, "Use 2–30 characters, starting with a letter or number.")
        try:
            with reviews.db() as con:
                if alias:
                    con.execute("""INSERT INTO study_profiles VALUES(?,?) ON CONFLICT(owner)
                                DO UPDATE SET alias=excluded.alias""", (owner, alias))
                else:
                    con.execute("DELETE FROM study_profiles WHERE owner=?", (owner,))
        except sqlite3.IntegrityError:
            raise HTTPException(409, "That display name is taken.")
        return {"ok": True}

    @app.post("/study/receipt")
    async def receipt(request: Request):
        owner = member(request)
        accounts.limit("receipt:" + owner, 12, 3600)
        ref = secrets.token_hex(12)
        with reviews.db() as con:
            con.execute("INSERT INTO study_receipts VALUES(?,?,?)", (ref, owner, int(time.time())))
        return {"ref": ref}
