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
        self.assertEqual(self.post(a).json()["remaining"],2)
        self.assertTrue(self.post(a).json()["cached"])
        self.assertEqual(self.ai.call_count,1)
        key = self.client.get("/code/history",headers=a).json()["items"][0]["id"]
        self.assertEqual(self.client.get("/code/history/"+key,headers=b).status_code,404)
        self.assertEqual(self.client.get("/code/history/"+key,headers=a).json()["code"],"return x;")
        self.assertEqual(self.post(a,language="cpp").json()["remaining"],1)
        self.assertEqual(self.post(a,test_observation="passed").json()["remaining"],0)
        self.assertEqual(self.post(a,code="new").status_code,429)
        self.assertTrue(self.post(a).json()["cached"])
        self.assertFalse(self.post(b).json()["cached"])
        self.client.post("/code/clear",headers=a)
        self.assertEqual(self.client.get("/code/history",headers=a).json()["items"],[])
        self.assertEqual(self.post(self.login("a")).status_code,429)
        with patch.object(reviews,"today",return_value="2099-01-01"):
            self.assertEqual(self.post(a).json()["remaining"],2)
        self.client.post("/code/logout",headers=a)
        self.assertEqual(self.client.get("/code/history",headers=a).status_code,401)

    def test_failures(self):
        self.google.return_value = dict(sub="a",aud="wrong")
        self.assertEqual(self.client.post("/code/login",json={"credential":"fake"}).status_code,401)
        self.assertEqual(self.client.post("/code/login",json={"invite":"wrong"}).status_code,403)
        a=self.login("a")
        self.ai.side_effect = HTTPException(502,"upstream error")
        self.assertEqual(self.post(a).status_code,502)
        self.assertEqual(self.client.get("/code/history",headers=a).json()["remaining"],3)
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
