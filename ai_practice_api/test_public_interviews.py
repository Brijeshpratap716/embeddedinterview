"""Access and feedback regression tests. Run from ai_practice_api."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient
import main
import reviews


class PublicInterviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = patch.object(reviews, "DATABASE", str(Path(self.temp.name) / "test.sqlite3"))
        self.db.start()
        self.addCleanup(self.db.stop)
        self.env = patch.dict("os.environ", {"OPENAI_API_KEY": "test", "AI_INVITE_CODE": "test-invite-123456789"})
        self.env.start()
        self.addCleanup(self.env.stop)
        self.ai = patch.object(main, "ai", new_callable=AsyncMock, side_effect=(f"Practice question {i}?" for i in range(100)))
        self.ai.start()
        self.addCleanup(self.ai.stop)
        reviews.init()
        main.init_interview_feedback()
        main.accounts.init()
        main.admin.init()
        main.site_analytics.init()
        main.admin.tokens.clear()
        main.sessions.clear()
        main.attempts.clear()
        main.accounts.attempts.clear()
        reviews.attempts.clear()
        self.client = TestClient(main.app)
        self.auth = {"Authorization": "Bearer " + reviews.issue("email:test")}
        self.domain = next(k for k in main.DOMAINS if k != "resume")

    def start(self, duration, headers=None, **extra):
        return self.client.post("/interview/start", headers=headers or {},
            json=dict(duration=duration, domain=self.domain, consent=True, **extra))

    def test_interview_transcription(self):
        import httpx, io, wave
        url = "/interview/transcribe"
        pcm = b"\x10\x00" * 16000
        token = self.start(5, ai_audio=True).json()["token"]
        headers = {"Content-Type": "application/octet-stream", "Authorization": "Bearer " + token}
        def send(data=pcm):
            return self.client.post(url, content=data, headers=headers)
        self.assertEqual(self.client.post(url, content=pcm).status_code, 401)
        self.assertEqual(send(b"bad").status_code, 422)
        self.assertEqual(send(bytes(32000)).status_code, 422)
        self.assertEqual(send(pcm * 121).status_code, 413)
        response = httpx.Response(200, request=httpx.Request("POST", "https://api.openai.com"),
                                  json={"text": "Use a mutex."})
        with patch.object(main, "STT_DAILY", 1), patch.object(httpx, "AsyncClient") as mock_client:
            post = mock_client.return_value.__aenter__.return_value.post
            post.return_value = response
            self.assertEqual(send().json(), {"text": "Use a mutex."})
            args = post.call_args.kwargs
            self.assertEqual(args["data"]["model"], main.STT_MODEL)
            for term in "mutex semaphore spinlock volatile ISR IRQ DMA MMU IOMMU IOCTL UART SPI I2C Cortex-A RTOS".split() + ["context switching"]:
                self.assertIn(term, args["data"]["prompt"])
            with wave.open(io.BytesIO(args["files"]["file"][1])) as audio:
                self.assertEqual((audio.getframerate(), audio.getnchannels(), audio.getsampwidth()), (16000, 1, 2))
                self.assertEqual(audio.readframes(16000), pcm)
            self.assertEqual(send().status_code, 429)
            post.assert_awaited_once()
        self.assertFalse(main.sessions[token]["transcribing"])

    def test_transcription_requires_opt_in_and_recovers_from_provider_failure(self):
        import httpx
        def send(token):
            return self.client.post("/interview/transcribe", content=b"aa" * 16000, headers={
                "Authorization": "Bearer " + token, "Content-Type": "application/octet-stream"})
        self.assertEqual(send(self.start(5).json()["token"]).status_code, 503)
        token = self.start(5, ai_audio=True).json()["token"]
        with patch.object(main, "transcribe_pcm", side_effect=httpx.ReadTimeout("offline")):
            self.assertEqual(send(token).status_code, 502)
        self.assertFalse(main.sessions[token]["transcribing"])
        self.assertFalse(main.sessions[token]["busy"])

    def test_resume_is_optional_and_project_evidence_is_isolated(self):
        import base64
        import json
        self.domain = "resume"
        self.assertEqual(self.start(5).status_code, 200)
        projects = [{"name": name, "area": "XR display", "facts": "Changed panel initialization"}
                    for name in ("XR glasses", "XR headset", "MicroLED panel")]
        def reply(prompt, data, maximum, schema=None):
            if schema == main.plan.PROFILE:
                return json.dumps({"level": "senior", "projects": projects})
            slot = data.get("next_slot") or data["slot"]
            self.assertEqual(data["experience"], "senior")
            self.assertEqual(data["company"], "Qualcomm")
            self.assertEqual("profile" in data, slot["kind"] == "resume")
            if slot["kind"] != "resume":
                self.assertNotIn("Changed panel initialization", str(data))
            question = f"How would you test {slot['topic']}?"
            return json.dumps({"question": question, "follow_up": False}) if schema else question
        with patch.object(main, "ai", side_effect=reply):
            start = self.start(10, self.auth, company="Qualcomm", filename="demo.txt",
                               resume=base64.b64encode(b"XR glasses").decode())
            token = start.json()["token"]
            session = main.sessions[token]
            self.assertIn(session["history"][0]["topic"], main.plan.COMPANIES["Qualcomm"]["topics"])
            for _ in range(9):
                result = self.client.post("/interview/answer", headers={"Authorization": "Bearer " + token},
                                          json={"answer": "I would measure the latency."})
                self.assertEqual(result.status_code, 200)
            turns = session["history"]
            self.assertEqual(sum(t["kind"] == "resume" for t in turns), 2)
            self.assertTrue(any(t.get("snippet") for t in turns))

    def test_balanced_schedule_including_probes(self):
        from collections import Counter
        for domain in ("mixed", "resume"):
            for company in ("all", "NVIDIA", "Qualcomm", "Apple"):
                for count in (0, 1, 8):
                    order = main.plan.rotation(company, "senior", domain)
                    order["projects"] = [{"area": f"system {i}"} for i in range(count)]
                    history = []
                    for n in range(40):
                        slot = main.plan.next_slot(order, history)
                        self.assertIsNotNone(slot)
                        if n == 7 and history[-1]["kind"] != "resume":
                            slot = dict(history[-1], probe=True, difficulty=slot["difficulty"])
                        history.append(slot)
                        used = Counter(t["project"] for t in history if "project" in t)
                        self.assertLessEqual(sum(used.values()) * 2, len(history))
                        self.assertLessEqual(max(used.values(), default=0), 2)
                        self.assertLessEqual(max(Counter(t["family"] for t in history).values()), 2)
                        if len(history) % 10 == 0:
                            self.assertEqual(Counter(t["difficulty"] for t in history[-10:]),
                                             {"medium": 5, "easy": 3, "hard": 2})

    def test_repeat_after_discard_and_new_login(self):
        with patch.object(main, "ai", new_callable=AsyncMock, side_effect=[
                "What is volatile?", "Explain VOLATILE!", "How does DMA work?", "What is volatile?"]):
            first = self.start(5, self.auth).json()
            topic = main.sessions[first["token"]]["history"][0]["topic"]
            self.client.post("/interview/discard", headers={"Authorization": "Bearer " + first["token"]})
            main.sessions.clear()
            auth = {"Authorization": "Bearer " + reviews.issue("email:test")}
            second = self.start(10, auth).json()
            self.assertEqual(second["question"], "How does DMA work?")
            self.assertNotEqual(main.sessions[second["token"]]["history"][0]["topic"], topic)
            other = {"Authorization": "Bearer " + reviews.issue("email:other")}
            self.assertEqual(self.start(5, other).json()["question"], first["question"])

    def test_browser_history_independent_of_network(self):
        with patch.object(main, "ai", new_callable=AsyncMock, side_effect=[
                "What is DMA?", "What is DMA?", "Explain IRQ latency."]):
            self.start(5, practice_id="a"*32)
            self.assertEqual(self.start(5, practice_id="a"*32).json()["question"], "Explain IRQ latency.")
        key = main.practice_key("guest:shared", {"practice_id": "b"*32})
        self.assertTrue(main.claim_question(key, "common", "What is DMA?"))
        self.assertFalse(main.claim_question(key, "scenario", "Explain DMA."))
        with reviews.db() as con:
            con.execute("UPDATE interview_seen SET created=0")
        reviews.prune()
        self.assertTrue(main.claim_question(key, "common", "What is DMA?"))

    def test_first_student_demo_prioritizes_three_fundamentals(self):
        for duration in (5, 10):
            with self.subTest(duration=duration):
                browser = ("a" if duration == 5 else "b") * 32
                result = self.start(duration, experience="junior", practice_id=browser)
                self.assertEqual(result.status_code, 200)
                session = main.sessions[result.json()["token"]]
                headers = {"Authorization": "Bearer " + result.json()["token"]}
                topics = session["order"]["common"][:3]
                self.assertCountEqual(topics, main.plan.INTRO_QUESTIONS)
                questions = [main.plan.INTRO_QUESTIONS[topic] for topic in topics]
                self.assertEqual(result.json()["question"], questions[0])
                for expected in questions[1:]:
                    turn = self.client.post("/interview/answer", headers=headers,
                                            json={"answer": "I am not sure."})
                    self.assertEqual(turn.status_code, 200)
                    self.assertEqual(turn.json()["question"], expected)
                self.assertEqual([t["topic"] for t in session["history"]],
                                 topics)
                slots = [main.plan.theory_slot(session["order"], i) for i in range(10)]
                self.assertEqual(sum(t["kind"] == "common" for t in slots), 5)
                self.assertEqual(len({t["topic"] for t in slots}), 10)
                repeated = main.fresh_order(session["candidate"], "all", "junior", beginner=True)
                self.assertFalse(repeated.get("intro", False))

    def test_first_student_order_is_shuffled(self):
        # Force two different permutations to exercise the scheduler without
        # relying on a probabilistic assertion.
        original = list(main.plan.INTRO_QUESTIONS)
        for expected in (original, list(reversed(original))):
            with patch.object(main.plan.secrets.SystemRandom, "sample", autospec=True,
                              side_effect=lambda self, population, k, **kw:
                                  expected if list(population) == original and k == len(original)
                                  else list(population)[:k]):
                order = main.fresh_order("new-student", "all", "junior", beginner=True)
                self.assertEqual([main.plan.theory_slot(order, i)["topic"] for i in range(3)],
                                 expected)

    def test_guest_demos_and_account_allowance(self):
        self.assertEqual(self.client.get("/interview/quota").json()["remaining"], 2)
        for duration in (5, 10):
            response = self.start(duration)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["seconds"], duration * 60)
            token = response.json()["token"]
            result = self.client.post("/interview/finish", headers={"Authorization": "Bearer " + token}, json={})
            self.assertEqual(result.status_code, 200)
        self.assertEqual(self.client.get("/interview/quota").json()["remaining"], 0)
        self.assertEqual(self.start(5).status_code, 429)
        self.assertEqual(self.start(15, invite="test-invite-123456789").status_code, 403)
        self.assertEqual(self.start(5, {"Authorization": "Bearer invalid"}).status_code, 401)
        self.assertEqual(self.start(5, self.auth).status_code, 200)

    def test_guest_global_cap_and_failed_start(self):
        from fastapi import HTTPException
        with patch.object(main, "GUEST_DAILY_STARTS", 1):
            with patch.object(main, "ai", new_callable=AsyncMock, side_effect=HTTPException(502, "test")):
                self.assertEqual(self.start(5).status_code, 502)
            self.assertEqual(self.client.get("/interview/quota").json()["remaining"], 1)
            self.assertEqual(self.start(10).status_code, 200)
            with patch.object(reviews, "client_ip", return_value="different-network"):
                self.assertEqual(self.start(5).status_code, 429)
            self.assertEqual(self.start(5, self.auth).status_code, 200)

    def test_public_durations_and_quota(self):
        for pair in ((5,5), (10,10), (5,10)):
            with self.subTest(pair=pair):
                auth = {"Authorization": "Bearer " + reviews.issue("email:" + str(pair))}
                for i, duration in enumerate(pair):
                    self.assertEqual(self.client.get("/interview/quota", headers=auth).json()["remaining"], 2-i)
                    self.assertEqual(self.start(duration, auth).status_code, 200)
                self.assertEqual(self.client.get("/interview/quota", headers=auth).json()["remaining"], 0)
                self.assertEqual(self.start(5, auth).status_code, 429)
                self.assertEqual(self.start(10, auth).status_code, 429)
                self.assertEqual(self.start(15, auth, invite="test-invite-123456789").status_code, 200)

    def test_legacy_usage_and_failed_start(self):
        with reviews.db() as con:
            con.execute("INSERT INTO usage VALUES(?,?,1)", (reviews.today(), "interview-free:5:email:test"))
        self.assertEqual(self.client.get("/interview/quota", headers=self.auth).json()["remaining"], 1)
        from fastapi import HTTPException
        with patch.object(main, "ai", new_callable=AsyncMock, side_effect=HTTPException(502, "test")):
            self.assertEqual(self.start(10, self.auth).status_code, 502)
        self.assertEqual(self.client.get("/interview/quota", headers=self.auth).json()["remaining"], 1)
        self.assertEqual(self.start(5, self.auth).status_code, 200)
        self.assertEqual(self.start(10, self.auth).status_code, 429)

    def test_long_interviews_still_require_invite(self):
        for duration in (15, 30, 60):
            self.assertEqual(self.start(duration, self.auth).status_code, 403)
            self.assertEqual(self.start(duration, self.auth, invite="test-invite-123456789").status_code, 200)

    def test_feedback_once_after_finish(self):
        session = self.start(5, self.auth).json()["token"]
        report = self.client.post("/interview/finish", headers={"Authorization":"Bearer "+session}, json={})
        self.assertEqual(report.status_code, 200)
        receipt = report.json()["feedback_receipt"]
        self.assertEqual(self.client.post("/interview/feedback", json={"receipt":receipt,"rating":6}).status_code, 400)
        for rating in (5, 1):
            self.assertEqual(self.client.post("/interview/feedback", json={"receipt":receipt,"rating":rating,"comment":"test"}).status_code, 200)
        with reviews.db() as con:
            self.assertEqual(con.execute("SELECT duration,rating,comment FROM interview_feedback").fetchall(), [(5,5,"test")])

    def test_admin_is_private_and_reports_real_activity(self):
        with patch.dict("os.environ", {"ADMIN_ACCESS_TOKEN": "test-admin-secret-" + "x"*40}):
            for endpoint in ("/admin/dashboard", "/admin/feedback.csv"):
                self.assertEqual(self.client.get(endpoint).status_code, 401)
                self.assertEqual(self.client.get(endpoint, headers=self.auth).status_code, 401)
            self.assertEqual(self.client.post("/admin/login",json={"password":"wrong"}).status_code,401)
            login = self.client.post("/admin/login",json={"password":"test-admin-secret-"+"x"*40})
            self.assertEqual(login.status_code,200)
            admin_auth = {"Authorization":"Bearer "+login.json()["token"]}
            session = self.start(5,self.auth).json()["token"]
            report = self.client.post("/interview/finish",headers={"Authorization":"Bearer "+session},json={})
            self.assertEqual(report.status_code,200)
            self.client.post("/interview/feedback",json={"receipt":report.json()["feedback_receipt"],"rating":5,"comment":"=1+1"})
            second = self.start(10,self.auth).json()["token"]
            self.assertEqual(self.client.post("/interview/discard",headers={"Authorization":"Bearer "+second},json={}).status_code,200)
            data = self.client.get("/admin/dashboard",headers=admin_auth)
            self.assertEqual(data.status_code,200)
            self.assertEqual(data.headers["cache-control"],"no-store")
            stats = data.json()["stats"]
            self.assertEqual((stats["started"],stats["completed"],stats["discarded"],stats["unique_users"]), (2,1,1,1))
            self.assertEqual(data.json()["items"][0]["comment"],"=1+1")
            self.assertEqual(self.client.get("/admin/dashboard?rating=1",headers=admin_auth).json()["total"],0)
            export = self.client.get("/admin/feedback.csv",headers=admin_auth)
            self.assertIn("'=1+1",export.text)
            self.assertEqual(self.client.post("/admin/logout",headers=admin_auth).status_code,200)
            self.assertEqual(self.client.get("/admin/dashboard",headers=admin_auth).status_code,401)

    def test_admin_disabled_without_secret(self):
        with patch.dict("os.environ", {"ADMIN_ACCESS_TOKEN":""}):
            self.assertEqual(self.client.get("/admin/dashboard").status_code,503)

    def test_website_analytics_counts_and_privacy(self):
        with patch.dict("os.environ", {"ADMIN_ACCESS_TOKEN": "test-admin-secret-" + "x"*40}):
            self.assertEqual(self.client.get("/admin/website").status_code,401)
            self.assertEqual(self.client.get("/admin/website",headers=self.auth).status_code,401)
            def view(visitor,visit,path):
                return self.client.post("/analytics/view",json=dict(visitor=visitor*32,visit=visit*32,path=path))
            self.assertEqual(view("a","b","/topics/rtos/").status_code,204)
            self.assertEqual(view("a","b","/problems/").status_code,204)
            self.assertEqual(view("a","c","/topics/rtos/").status_code,204)
            self.assertEqual(view("d","e","/mock-interview/").status_code,204)
            self.assertEqual(view("d","e","/admin/").status_code,400)
            self.assertEqual(view("d","e","/topics/?secret=123").status_code,400)
            login=self.client.post("/admin/login",json={"password":"test-admin-secret-"+"x"*40})
            headers={"Authorization":"Bearer "+login.json()["token"]}
            res=self.client.get("/admin/website?days=1",headers=headers)
            self.assertEqual(res.status_code,200)
            self.assertEqual(res.headers["cache-control"],"no-store")
            data=res.json()
            self.assertEqual((data["visitors"],data["visits"],data["views"],data["returning"],data["repeat_period"]),(2,3,4,1,1))
            self.assertEqual(data["pages"][0],{"path":"/topics/rtos/","views":2,"visitors":1})
            self.assertNotIn("visitor",data["pages"][0])

if __name__ == "__main__":
    unittest.main()
