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
