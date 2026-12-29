import os
import tempfile
import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
from fastapi import HTTPException
import main
import reviews

class Reviews(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.enterContext(patch.object(reviews, "DATABASE", tmp.name+"/db"))
        self.enterContext(patch.dict(os.environ, OPENAI_API_KEY="mock", AI_INVITE_CODE="a"*16))
        self.enterContext(patch.object(reviews, "CLIENT", "client"))
        self.google = self.enterContext(patch.object(reviews.id_token, "verify_oauth2_token"))
        self.ai = self.enterContext(patch.object(main, "generate_review", return_value={"total":81}))
        reviews.attempts.clear()
        self.client = self.enterContext(TestClient(main.app))
        self.payload = dict(consent=True, title="X", code="return x;", language="c", problem="X")

    def login(self, sub):
        self.google.return_value = dict(sub=sub,aud="client")
        result = self.client.post("/code/login", json={"credential":"fake"})
        self.assertEqual(result.status_code, 200)
        return {"Authorization":"Bearer "+result.json()["token"]}

    def post(self, headers, **changes):
        return self.client.post("/code/evaluate", json={**self.payload,**changes},headers=headers)

    def test_reminder_directory(self):
        import community
        import time
        import csv
        import io
        self.enterContext(patch.dict(os.environ, ADMIN_ACCESS_TOKEN="a"*42))
        self.enterContext(patch.dict(community.cache, data=({"p/x"},{"arm/a"},{}), until=time.monotonic()+120))
        token = self.client.post("/admin/login",json={"password":"a"*42}).json()["token"]
        admin_headers = {"Authorization":"Bearer "+token}
        user = self.login("manual")
        directory = "/admin/directory"
        export = "/admin/reminders.csv"
        prefs = "/account/reminders"
        for path in [directory,export]:
            self.assertEqual(self.client.get(path,headers=user).status_code,401)
            self.assertEqual(self.client.get(path).status_code,401)
        def rows():
            return self.client.get(directory,headers=admin_headers).json()["users"]
        def contacts():
            return list(csv.DictReader(io.StringIO(self.client.get(export,headers=admin_headers).text)))
        data = dict(action="subscribe",email="practice@example.com",name="=Test")
        self.assertEqual(self.client.post(prefs,json=data,headers=user).status_code,400)
        self.assertFalse(contacts())
        data["consent"] = True
        response = self.client.post(prefs,json=data,headers=user)
        self.assertEqual(response.json(),{"status":"Pending confirmation"})
        self.assertFalse(contacts())
        link = rows()[0]["link"]
        payload = dict(action="confirm",code=link.split("/")[-1])
        self.assertEqual(self.client.post("/reminders",json=payload).status_code,200)
        self.assertEqual(self.client.post("/reminders",json=payload).status_code,400)
        contact = contacts()[0]
        self.assertEqual(contact["name"],"'=Test")
        self.assertNotIn(data["email"], self.client.post("/study/rankings",json={}).text)
        self.client.post("/reminders",json=dict(action="stop",code=contact["unsubscribe_url"].split("/")[-1]))
        self.assertFalse(contacts())
        self.assertFalse(rows()[0]["email"])
        self.google.return_value=dict(sub="verified",aud="client",email_verified=True,
                                      email="member@example.com",name="Member")
        self.client.post("/code/login",json={"credential":"fake"})
        self.assertFalse(contacts())
        login=self.client.post("/code/login",json={"credential":"fake","reminders":True})
        self.assertNotIn("member@example.com",login.text)
        self.assertEqual(contacts()[0]["email"],"member@example.com")
        self.assertFalse(rows()[0]["link"])
        self.client.post(prefs,json={"action":"stop"},headers={"Authorization":"Bearer "+login.json()["token"]})
        self.assertFalse(contacts())

    def test_dashboard_theory(self):
        import community
        import time
        catalog = ({"p/x"}, {"arm/a", "rtos/b"}, {})
        self.enterContext(patch.dict(community.cache, data=catalog, until=time.monotonic()+500))
        for sub, items in [("a", ["arm/a","rtos/b"]), ("b", ["arm/a","rtos/b"]),
                           ("c", ["arm/a","article/test","p/x","obsolete/q"])]:
            user = self.login(sub)
            self.client.post("/account/progress", headers=user, json={"items":dict.fromkeys(items,True)})
        path = "/study/rankings"
        self.assertNotIn("theory", self.client.post(path).json()["boards"])
        board = self.client.post(path+"?dashboard=true", headers=user).json()["boards"]["theory"]
        self.assertEqual(board["rank"], 3)
        self.assertNotIn("score", board)
        public = self.client.post(path+"?dashboard=true").json()["boards"]["theory"]
        self.assertEqual(public["top"], board["top"])
        for row in public["top"]:
            self.assertEqual(set(row), {"rank", "name"})
        self.assertEqual([r["rank"] for r in board["top"]], [1,1,3])

    def test_nicknames(self):
        import community
        catalog = ({"p/x"}, set(), {})
        with reviews.db() as con:
            for n in range(4):
                con.execute("INSERT INTO completed VALUES(?,?)", (f"email:{n}", "p/x"))
            con.execute("INSERT INTO study_profiles VALUES('email:0','MyName')")
            con.execute("INSERT INTO rank_hidden VALUES('email:3')")
        first = community.results(None, catalog)
        names = [row["name"] for row in first["boards"]["coding"]["top"]]
        self.assertIn("MyName", names)
        self.assertEqual(len(set(names)), 3)
        self.assertEqual(first, community.results(None, catalog))
        for n in (1, 2):
            result = community.results(f"email:{n}", catalog)
            self.assertIn(result["alias"], names)
            self.assertRegex(result["alias"], r"^[A-Za-z]+_[0-9]+$")
            self.assertFalse(result["ranked"])
        self.assertEqual(community.results("email:3", catalog)["alias"], "")
        self.assertNotIn("email:", str(first))

    def test_ranked_passing_solutions(self):
        import community
        import time
        catalog = ({"p/x","p/y"},set(),{})
        self.enterContext(patch.dict(community.cache, data=catalog, titles={"p/x":"X","p/y":"Y"},
                                     until=time.monotonic()+500))
        a,b,c = [self.login(sub) for sub in ("first","second","third")]
        passed = dict(item="p/x", automatic=True, test_observation="✓ All tests passed")
        self.assertEqual(self.post(a, **passed).status_code,409)
        for n, user in enumerate((a,b,c)):
            result = self.client.post("/study/profile",headers=user,json={"alias":"user"+str(n),"autoScore":True})
            self.assertEqual(result.status_code,200)
            updates = {"p/x":True}
            if n==2:
                updates["p/y"]=True
            self.client.post("/account/progress",headers=user,json={"items":updates,"activity":["p/x"]})
        self.ai.return_value={"total":100}
        self.assertEqual(self.post(a, **passed).json()["rankPoints"],10)
        self.ai.return_value={"total":94}
        self.assertEqual(self.post(b, **passed).json()["rankPoints"],9.4)
        self.assertEqual(self.post(b, **passed).json()["rankPoints"],9.4)
        self.assertEqual(self.ai.call_count,2)
        self.ai.return_value={"total":60}
        self.assertEqual(self.post(b, code="return 0;",**passed).json()["rankPoints"],9.4)
        def board():
            return self.client.post("/study/rankings",json={}).json()["boards"]["coding"]["top"]
        self.assertEqual([(u["name"],u["ai"]) for u in board()],
                         [("user2",0),("user0",10),("user1",9.4)])
        self.ai.return_value={"total":100}
        self.post(b, code="return 1;",**passed)
        self.assertEqual([u["rank"] for u in board()],[1,2,2])
        response=self.client.post("/account/progress",headers=a,json={"items":{"p/x":False}})
        self.assertEqual(sum(response.json()["activity"].values()),1)
        self.assertEqual([u["name"] for u in board()],["user2","user1"])

    def test_isolation_and_quota(self):
        a,b = self.login("a"),self.login("b")
        self.assertEqual(self.post(a,consent=False).status_code,400)
        self.assertEqual(self.post(a).json()["remaining"],None)
        self.assertTrue(self.post(a).json()["cached"])
        self.assertEqual(self.ai.call_count,1)
        key = self.client.get("/code/history",headers=a).json()["items"][0]["id"]
        self.assertEqual(self.client.get("/code/history/"+key,headers=b).status_code,404)
        self.assertEqual(self.client.get("/code/history/"+key,headers=a).json()["code"],"return x;")
        self.assertEqual(self.post(a,language="cpp").json()["remaining"],None)
        for i in range(97):
            if i % 20 == 0:
                reviews.attempts.clear()  # Simulate submissions over several minutes.
            self.assertEqual(self.post(a,code=f"return {i};").status_code,200)
        self.assertEqual(self.post(a,test_observation="passed").json()["remaining"],None)
        self.assertEqual(self.post(a,code="new").status_code,200)
        self.assertTrue(self.post(a,test_observation="passed").json()["cached"])
        self.assertFalse(self.post(b).json()["cached"])
        self.client.post("/code/clear",headers=a)
        self.assertEqual(self.client.get("/code/history",headers=a).json()["items"],[])
        self.assertEqual(self.post(self.login("a")).status_code,200)
        with patch.object(reviews,"today",return_value="2099-01-01"):
            self.assertEqual(self.post(a).json()["remaining"],None)
        self.client.post("/code/logout",headers=a)
        self.assertEqual(self.client.get("/code/history",headers=a).status_code,401)

    def test_guest_quota_and_privacy(self):
        self.assertEqual(self.client.get("/code/quota").json(), {"remaining":None, "limit":None})
        self.assertEqual(self.post({},consent=False).status_code,400)
        self.assertEqual(self.post({"Authorization":"Bearer invalid"}).status_code,401)
        self.ai.side_effect = HTTPException(502,"upstream error")
        self.assertEqual(self.post({}).status_code,502)
        self.ai.side_effect = None
        for _ in range(12):
            self.assertIsNone(self.post({}).json()["remaining"])
        self.assertEqual(self.post({}).status_code,200)
        self.assertEqual(self.client.get("/code/history").status_code,401)
        with reviews.db() as con:
            self.assertEqual(con.execute("SELECT count(*) FROM reviews").fetchone()[0],0)
        with patch.object(reviews,"client_ip",return_value="other-network"):
            self.assertEqual(self.post({}).json()["remaining"],None)
        self.assertEqual(self.post(self.login("guest-upgrade")).json()["remaining"],None)
        with patch.object(reviews,"today",return_value="2099-01-01"):
            self.assertEqual(self.post({}).json()["remaining"],None)

    def test_failures(self):
        self.google.return_value = dict(sub="a",aud="wrong")
        self.assertEqual(self.client.post("/code/login",json={"credential":"fake"}).status_code,401)
        self.assertEqual(self.client.post("/code/login",json={"invite":"wrong"}).status_code,403)
        a=self.login("a")
        self.ai.side_effect = HTTPException(502,"upstream error")
        self.assertEqual(self.post(a).status_code,502)
        self.assertEqual(self.client.get("/code/history",headers=a).json()["remaining"],None)
        reviews.reserve_global(1)
        reviews.init()
        with self.assertRaises(HTTPException):
            reviews.reserve_global(1)

    def test_invite(self):
        def access(device):
            r=self.client.post("/code/login",json={"invite":"a"*16,"device":device*32})
            return {"Authorization":"Bearer "+r.json()["token"]}
        self.post(access("x"))
        self.assertEqual(self.client.get("/code/history",headers=access("y")).json()["items"],[])
        self.assertTrue(self.post(access("x")).json()["cached"])


class CompactReview(unittest.IsolatedAsyncioTestCase):
    async def test_corrected_code_and_compact_prompt(self):
        import json
        review = dict(correctness=100, complexity=100, edge_cases=100, code_quality=100,
                      time_complexity="O(1)", space_complexity="O(1)", strengths="Correct XOR.",
                      issues="No issues found.", improvements="No required changes.",
                      corrected_code="// Toggle the nth bit using XOR\nreturn v ^ (UINT32_C(1) << n);")
        with patch.object(main, "ai", return_value=json.dumps(review)) as model:
            result = await main.generate_review({"code": "return v;", "language": "c"})
        self.assertEqual(result["total"], 100)
        self.assertEqual(result["corrected_code"], review["corrected_code"])
        self.assertIn("ONE short sentence", model.call_args.args[0])
        self.assertIn("corrected_code", main.REVIEW_SCHEMA["required"])
        self.assertTrue(model.call_args.kwargs["unlimited_review"])
        with self.assertRaises(ValueError):
            main.review_score({k: v for k, v in review.items() if k != "corrected_code"})
