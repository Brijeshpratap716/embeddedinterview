"""Public opt-in leaderboards. Only published catalog entries earn credit."""
import asyncio
import json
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
                    cache["titles"] = data.get("titles", {})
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


def record(con, owner, item, total):
    if type(total) is int and 0 <= total <= 100:
        con.execute("""INSERT INTO coding_points VALUES(?,?,?)
                       ON CONFLICT(owner,item) DO UPDATE SET best=max(best,excluded.best)""",
                    (owner,item,total))


def import_reviews(con, owner):
    # Only exact, unambiguous titles and reviews with passing test observations.
    titles = cache.get("titles", {})
    lookup = {}
    for item, title in titles.items():
        lookup[title] = None if title in lookup else item
    for title, result in con.execute("""SELECT title,result FROM reviews
            WHERE owner=? AND tests LIKE '✓ All tests passed%' AND length(trim(code))>0""", (owner,)):
        if lookup.get(title):
            record(con,owner,lookup[title],json.loads(result).get("total"))


def results(owner, content):
    coding, articles, posts = content
    totals = {"coding": {}, "articles": {}, "forum": {}}
    mine = []
    points, graded, personal = {}, {}, {}
    with reviews.db() as con:
        profiles = dict(con.execute("SELECT owner,alias FROM study_profiles"))
        ranked = bool(con.execute("SELECT 1 FROM rank_opt_in WHERE owner=?", (owner,)).fetchone())
        for who, item, best in con.execute("""SELECT c.owner,c.item,b.best FROM completed c
            LEFT JOIN coding_points b ON b.owner=c.owner AND b.item=c.item
            LEFT JOIN study_profiles p ON p.owner=c.owner
            WHERE (p.owner IS NOT NULL OR c.owner=?) AND (c.item LIKE 'p/%' OR c.item LIKE 'article/%')""", (owner,)):
            key = "coding" if item in coding else "articles" if item in articles else None
            if key == "coding" and best is not None:
                points[who] = points.get(who,0) + best
                graded[who] = graded.get(who,0) + 1
                if who == owner:
                    personal[item] = best
            if key:
                totals[key][who] = totals[key].get(who, 0) + 1
        for ref, who in con.execute("SELECT ref,owner FROM study_receipts"):
            if ref in posts:
                totals["forum"][who] = totals["forum"].get(who, 0) + 1
                if who == owner:
                    mine.append(ref)
    boards = {}
    for key, scores in totals.items():
        # Compare integer hundred-point totals. Scale to tenths only for display.
        def value(w):
            return (scores.get(w,0), points.get(w,0) if key=="coding" else 0)
        def entry(w):
            result = dict(score=scores.get(w,0),rank=ranks.get(value(w)) if w in profiles else None)
            if key=="coding":
                result.update(ai=points.get(w,0)/10,graded=graded.get(w,0))
            return result
        ordered = sorted((w for w in scores if w in profiles),
                         key=lambda w:(-value(w)[0],-value(w)[1],profiles[w].casefold()))
        ranks = {}
        for n, w in enumerate(ordered, 1):
            ranks.setdefault(value(w), n)
        boards[key] = dict(top=[dict(name=profiles[w], **entry(w)) for w in ordered[:20]], **entry(owner))
    return dict(boards=boards, ranked=ranked, personal=personal, alias=profiles.get(owner, ""), posts=mine, published={k: posts[k] for k in mine})


def install(app, body):
    @app.post("/study/rankings")
    async def rankings(request: Request):
        owner = member(request) if request.headers.get("authorization") else None
        return results(owner, await catalog())

    @app.post("/study/profile")
    async def profile(request: Request):
        owner = member(request)
        data = await body(request, 512)
        alias = data.get("alias")
        if not isinstance(alias, str) or (alias and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._-]{1,29}", alias)):
            raise HTTPException(400, "Use 2–30 characters, starting with a letter or number.")
        if alias and data.get("autoScore") is True:
            await catalog()
        try:
            with reviews.db() as con:
                if alias:
                    con.execute("""INSERT INTO study_profiles VALUES(?,?) ON CONFLICT(owner)
                                DO UPDATE SET alias=excluded.alias""", (owner, alias))
                    if data.get("autoScore") is True:
                        con.execute("INSERT OR IGNORE INTO rank_opt_in VALUES(?)",(owner,))
                        import_reviews(con,owner)
                else:
                    con.execute("DELETE FROM rank_opt_in WHERE owner=?", (owner,))
                    con.execute("DELETE FROM coding_points WHERE owner=?", (owner,))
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
