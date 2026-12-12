"""Consent-based first-party website statistics, separate from interview data."""
import datetime
import re
import time

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import Response

import accounts
import admin
import reviews

router = APIRouter()
ID = re.compile(r"[a-f0-9]{32}")
PATH = re.compile(r"/(?:[a-zA-Z0-9_-]+/){0,6}")
SECTIONS = {"topics", "questions", "problems", "articles", "companies", "forum",
            "quiz", "roadmap", "mock-interview", "about", "contact", "privacy", "terms"}


def init():
    with reviews.db() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS website_views(
            day TEXT NOT NULL, visitor TEXT NOT NULL, visit TEXT NOT NULL,
            path TEXT NOT NULL, views INTEGER NOT NULL,
            PRIMARY KEY(day,visitor,visit,path));
        CREATE INDEX IF NOT EXISTS website_views_visitor ON website_views(visitor,day);
        CREATE TABLE IF NOT EXISTS website_analytics_meta(key TEXT PRIMARY KEY,value INTEGER);
        """)
        con.execute("INSERT OR IGNORE INTO website_analytics_meta VALUES('tracking_since',?)",(int(time.time()),))
    prune()


def prune():
    with reviews.db() as con:
        con.execute("DELETE FROM website_views WHERE day < date('now','-89 days')")


@router.post("/analytics/view", status_code=204)
async def view(request: Request):
    # Independent throttle, not the interview API request quota.
    accounts.limit("site-view:"+reviews.client_ip(request),120,60)
    raw = bytearray()
    async for chunk in request.stream():
        raw.extend(chunk)
        if len(raw)>2048:
            raise HTTPException(413,"Request too large.")
    import json
    try:
        data=json.loads(raw)
        visitor, visit, path = (data[k] for k in ("visitor","visit","path"))
        if not all(isinstance(v,str) for v in (visitor,visit,path)):
            raise ValueError()
        if not ID.fullmatch(visitor) or not ID.fullmatch(visit) or len(path)>300 or not PATH.fullmatch(path):
            raise ValueError()
        if path!="/" and path.split("/")[1] not in SECTIONS:
            raise ValueError()
    except (ValueError,TypeError,KeyError):
        raise HTTPException(400,"Invalid analytics event.")
    day=reviews.today()
    with reviews.db() as con:
        # Bound database writes, even when the public endpoint is abused.
        cur=con.execute("""INSERT INTO usage VALUES(?, 'website-views', 1)
            ON CONFLICT(day,owner) DO UPDATE SET calls=calls+1 WHERE calls < 100000""",(day,))
        if not cur.rowcount:
            return Response(status_code=204)
        con.execute("""INSERT INTO website_views VALUES(?,?,?,?,1)
            ON CONFLICT(day,visitor,visit,path) DO UPDATE SET views=views+1""",
            (day,reviews.digest("site:"+visitor),reviews.digest("visit:"+visitor+":"+visit),path))
    return Response(status_code=204)


def summary(days):
    now=datetime.datetime.now(datetime.timezone.utc).date()
    since=(now-datetime.timedelta(days=days-1)).isoformat()
    today=now.isoformat()
    with reviews.db() as con:
        def counts(day):
            return con.execute("""SELECT COUNT(DISTINCT visitor),COUNT(DISTINCT visit),COALESCE(SUM(views),0)
                FROM website_views WHERE day>=?""",(day,)).fetchone()
        visitors,visits,views=counts(since)
        today_visitors,today_visits,today_views=counts(today)
        returning=con.execute("""SELECT COUNT(*) FROM (
            SELECT visitor FROM website_views
            GROUP BY visitor HAVING MAX(day)>=? AND COUNT(DISTINCT visit)>1)""",(since,)).fetchone()[0]
        repeat_period=con.execute("""SELECT COUNT(*) FROM (
            SELECT visitor FROM website_views WHERE day>=? GROUP BY visitor HAVING COUNT(DISTINCT visit)>1)""",(since,)).fetchone()[0]
        new=con.execute("""SELECT COUNT(*) FROM (
            SELECT visitor FROM website_views GROUP BY visitor HAVING MIN(day)>=?)""",(since,)).fetchone()[0]
        pages=[dict(path=p,views=v,visitors=u) for p,v,u in con.execute("""
            SELECT path,SUM(views),COUNT(DISTINCT visitor) FROM website_views WHERE day>=?
            GROUP BY path ORDER BY SUM(views) DESC,path LIMIT 50""",(since,))]
        sections=[dict(name=p,views=v,visitors=u) for p,v,u in con.execute("""
            SELECT CASE WHEN path='/' THEN 'Home' ELSE substr(path,2,instr(substr(path,2),'/')-1) END AS section,
            SUM(views),COUNT(DISTINCT visitor) FROM website_views WHERE day>=?
            GROUP BY section ORDER BY SUM(views) DESC,section""",(since,))]
        daily=[dict(day=d,visitors=u,visits=s,views=v) for d,u,s,v in con.execute("""
            SELECT day,COUNT(DISTINCT visitor),COUNT(DISTINCT visit),SUM(views)
            FROM website_views WHERE day>=? GROUP BY day ORDER BY day""",(since,))]
        tracking=con.execute("SELECT value FROM website_analytics_meta WHERE key='tracking_since'").fetchone()[0]
    return dict(visitors=visitors,visits=visits,views=views,returning=returning,
                first_seen=new,repeat_period=repeat_period,today_visitors=today_visitors,
                today_visits=today_visits,today_views=today_views,pages=pages,sections=sections,daily=daily,
                tracking_since=tracking)


@router.get("/admin/website")
async def website(request: Request,days:int=Query(30,ge=1,le=90)):
    admin.require_admin(request)
    return summary(days)
