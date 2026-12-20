import os
import tempfile
import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
import accounts
import main
import reviews


class AccountTests(unittest.TestCase):
    def setUp(self):
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(reviews, 'DATABASE', tmp+'/accounts.sqlite3'))
        self.enterContext(patch.dict(os.environ, OPENAI_API_KEY='fake',AI_INVITE_CODE='x'*18))
        accounts.attempts.clear()
        reviews.attempts.clear()
        self.client=self.enterContext(TestClient(main.app))

    def auth(self,action="login",**kw):
        data=dict(action=action,email="Student@example.com",password="my sample passphrase!")
        return self.client.post("/account/password",json={**data,**kw})

    def headers(self,auth):
        self.assertEqual(auth.status_code,200)
        return {"Authorization":"Bearer "+auth.json()["token"]}

    def sync(self,headers,**data):
        return self.client.post("/account/progress",json=data,headers=headers)

    def test_two_devices(self):
        a=self.headers(self.auth("register"))
        b=self.headers(self.auth(email="student@example.com"))
        ids={"p/missing-number":True,"c/const":True}
        self.sync(a,items=ids,best=8)
        snapshot=self.sync(b).json()
        self.assertEqual(set(snapshot["done"]),set(ids))
        self.assertEqual(snapshot["best"],8)
        self.sync(b,items={"c/const":False},best=5)
        self.sync(a,items={"rtos/task":True})
        self.assertEqual(set(self.sync(b).json()["done"]),{"rtos/task","p/missing-number"})
        self.assertEqual(self.sync(a).json()["best"],8)
        self.assertEqual(self.sync(b,best=11).status_code,400)
        self.assertEqual(self.sync(a,items={"__proto__":True}).status_code,400)
        c=self.headers(self.auth("register",email="another@example.com"))
        self.assertEqual(self.sync(c).json()["done"],[])
        self.assertEqual(self.sync({}).status_code,401)
        reviews.init()
        accounts.init()
        self.assertEqual(self.sync(b).json()["best"],8)
        self.assertEqual(self.sync(self.headers(self.auth())).json()["best"],8)

    def test_session_lifetime(self):
        with patch.object(reviews.time, "time", return_value=2000000000) as clock:
            headers = [{"Authorization": "Bearer " + reviews.issue(owner)}
                       for owner in ("email:test", "google:test", "invite:test")]
            with reviews.db() as con:
                hashes = {row[0] for row in con.execute("SELECT token_hash FROM login_sessions")}
            self.assertEqual(hashes, {reviews.digest(h["Authorization"][7:]) for h in headers})
            clock.return_value += 3600
            for h in headers[:2]:
                self.assertEqual(self.sync(h).status_code, 200)
            self.assertEqual(self.client.get("/code/history", headers=headers[2]).status_code, 401)
            clock.return_value = 2000000000 + 30 * 86400
            for h in headers[:2]:
                self.assertEqual(self.sync(h).status_code, 401)
            reviews.prune()
            with reviews.db() as con:
                self.assertEqual(con.execute("SELECT COUNT(*) FROM login_sessions").fetchone()[0], 0)

    def test_password(self):
        self.assertEqual(self.auth("register",password="abc").status_code,400)
        self.assertEqual(self.auth("register",email="not-an-email").status_code,400)
        signup=self.auth("register")
        a=self.headers(signup)
        self.assertEqual(self.auth("register").status_code,409)
        self.assertEqual(self.auth(password="another long password").status_code,401)
        with reviews.db() as con:
            row=con.execute("SELECT * FROM accounts").fetchone()
            self.assertTrue(row[2].startswith("$argon2id$"))
            self.assertNotIn(signup.json()["recovery"],row)
        self.sync(a,best=9)
        data=dict(recovery=signup.json()["recovery"],password="changed passphrase!")
        b=self.headers(self.auth("recover",**data))
        self.assertEqual(self.sync(a).status_code,401)
        self.assertEqual(self.sync(b).json()["best"],9)
        self.assertEqual(self.auth("recover",**data).status_code,401)
        self.assertEqual(self.auth().status_code,401)
        self.assertEqual(self.auth(password=data["password"]).status_code,200)
        self.client.post("/code/logout",headers=b)
        self.assertEqual(self.sync(b).status_code,401)

    def test_google_and_local(self):
        a=self.headers(self.auth("register"))
        self.sync(a,best=8)
        with patch.object(reviews,"CLIENT","client"),patch.object(reviews.id_token,"verify_oauth2_token",
                return_value=dict(aud="client",sub="id1",email="student@example.com")):
            def google():
                return self.headers(self.client.post("/code/login",json={"credential":"mock"}))
            b=google()
            self.assertIsNone(self.sync(b).json()["best"])
            self.sync(b,best=4)
            self.assertEqual(self.sync(google()).json()["best"],4)
            self.assertEqual(self.sync(a).json()["best"],8)
