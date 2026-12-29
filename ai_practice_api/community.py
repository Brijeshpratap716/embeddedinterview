"""Pseudonymous leaderboards. Only published catalog entries earn credit."""
import asyncio
import json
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
                    cache["data"] = (set(data["coding"]), set(data.get("theory", [])), data["posts"])
                    restore_history(cache["titles"])
                    cache["until"] = time.monotonic() + (180 if data.get("theory") else 10)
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


def restore_history(titles):
    """Use retained passing reviews only for problems still marked solved."""
    lookup = {}
    for item, title in titles.items():
        lookup[title] = None if title in lookup else item
    with reviews.db() as con:
        rows = con.execute("""SELECT r.owner,r.title,date(r.created,'unixepoch'),r.result
                FROM reviews r LEFT JOIN rank_hidden h ON h.owner=r.owner
                WHERE h.owner IS NULL AND (r.owner LIKE 'email:%' OR r.owner LIKE 'google:%')
                AND r.tests LIKE '✓ All tests passed%' AND length(trim(r.code))>0""")
        for who,title,day,result in rows:
            item = lookup.get(title)
            if not item or not day or not con.execute("SELECT 1 FROM completed WHERE owner=? AND item=?", (who,item)).fetchone():
                continue
            record(con,who,item,json.loads(result).get("total"))
            con.execute("""INSERT INTO review_dates SELECT ?,?,? WHERE NOT EXISTS
                        (SELECT 1 FROM study_dates WHERE owner=? AND item=?)
                        ON CONFLICT(owner,item) DO UPDATE SET day=min(day,excluded.day)""",
                        (who,item,day,who,item))


PREFIXES = "Kernel Bit Stack Firmware Interrupt UART Cache DMA Binary GPIO Cortex Logic Timer Debug RTOS Signal Pixel Bus Serial Boot".split()
SUFFIXES = "Ninja Wizard Master Fox King Falcon Panda Otter Tiger Owl Lynx Hawk Pilot Rover Scout Knight Ranger Gecko Wolf Ace".split()


def assign_nickname(con, who):
    # Reserve names in the same unique namespace as user-selected aliases.
    for attempt in range(12):
        suffix = secrets.randbelow(90) + 10 if attempt < 5 else secrets.randbelow(900000) + 100000
        name = f"{secrets.choice(PREFIXES)}{secrets.choice(SUFFIXES)}_{suffix}"
        inserted = con.execute("""INSERT OR IGNORE INTO study_profiles(owner,alias)
            SELECT ?,? WHERE NOT EXISTS (SELECT 1 FROM rank_hidden WHERE owner=?)""",
            (who, name, who))
        if inserted.rowcount:
            return name
        existing = con.execute("SELECT alias FROM study_profiles WHERE owner=?", (who,)).fetchone()
        if existing:
            return existing[0]
        if con.execute("SELECT 1 FROM rank_hidden WHERE owner=?", (who,)).fetchone():
            return None
    raise HTTPException(503, "Please retry loading the rankings.")


def results(owner, content):
    coding, theory, posts = content
    totals = {"coding": {}, "theory": {}, "forum": {}}
    mine = []
    points, graded, personal = {}, {}, {}
    with reviews.db() as con:
        profiles = dict(con.execute("SELECT owner,alias FROM study_profiles"))
        hidden = {row[0] for row in con.execute("SELECT owner FROM rank_hidden")}
        ranked = bool(con.execute("SELECT 1 FROM rank_opt_in WHERE owner=?", (owner,)).fetchone())
        for who, item, best in con.execute("""SELECT c.owner,c.item,b.best FROM completed c
            LEFT JOIN coding_points b ON b.owner=c.owner AND b.item=c.item
            WHERE (c.owner LIKE 'email:%' OR c.owner LIKE 'google:%' OR c.owner IN (SELECT owner FROM study_profiles))
            AND c.item NOT LIKE 'article/%'"""):
            key = "coding" if item in coding else "theory" if item in theory else None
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
        participants = set().union(*totals.values())
        if owner:
            participants.add(owner)
        for who in participants.difference(hidden, profiles):
            nickname = assign_nickname(con, who)
            if nickname:
                profiles[who] = nickname
            else:
                hidden.add(who)
    boards = {}
    for key, scores in totals.items():
        # Compare integer hundred-point totals. Scale to tenths only for display.
        def value(w):
            return (scores.get(w,0), points.get(w,0) if key=="coding" else 0)
        def entry(w):
            result = dict(rank=ranks.get(value(w)) if w not in hidden else None)
            if key != "theory":
                result["score"] = scores.get(w, 0)
            if key=="coding":
                result.update(ai=points.get(w,0)/10,graded=graded.get(w,0))
            return result
        ordered = sorted((w for w in scores if w not in hidden),
                         key=lambda w:(-value(w)[0],-value(w)[1],profiles[w].casefold()))
        ranks = {}
        for n, w in enumerate(ordered, 1):
            ranks.setdefault(value(w), n)
        boards[key] = dict(top=[dict(name=profiles[w], **entry(w)) for w in ordered[:20]],
                           participants=len(ordered), **entry(owner))
    return dict(boards=boards, hidden=owner in hidden, ranked=ranked, personal=personal, alias=profiles.get(owner, ""), posts=mine, published={k: posts[k] for k in mine})


def valid_alias(name):
    import unicodedata
    return (isinstance(name, str) and 1 <= len(name) <= 30
            and name[0].isalnum() and name.casefold() != "anonymous"
            and all(c.isalnum() or c in " ._-'’" or unicodedata.category(c) in ("Mn","Mc")
                    for c in name))


def install(app, body):
    @app.post("/study/rankings")
    async def rankings(request: Request, dashboard: bool = False):
        owner = member(request) if request.headers.get("authorization") else None
        coding, theory, posts = await catalog()
        result = results(owner, (coding, theory if dashboard else set(), posts))
        if not dashboard:
            result["boards"].pop("theory")
        return result

    @app.post("/study/profile")
    async def profile(request: Request):
        owner = member(request)
        data = await body(request, 512)
        alias = data.get("alias")
        if alias != "" and not valid_alias(alias):
            raise HTTPException(400, "Choose a name other than Anonymous. Use up to 30 letters, numbers, spaces, periods, underscores, apostrophes or hyphens.")
        if alias and data.get("autoScore") is True:
            await catalog()
        try:
            with reviews.db() as con:
                if alias:
                    con.execute("DELETE FROM rank_hidden WHERE owner=?", (owner,))
                    con.execute("""INSERT INTO study_profiles VALUES(?,?) ON CONFLICT(owner)
                                DO UPDATE SET alias=excluded.alias""", (owner, alias))
                    if data.get("autoScore") is True:
                        con.execute("INSERT OR IGNORE INTO rank_opt_in VALUES(?)",(owner,))
                        import_reviews(con,owner)
                else:
                    con.execute("INSERT OR IGNORE INTO rank_hidden VALUES(?)",(owner,))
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
