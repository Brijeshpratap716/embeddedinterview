import base64
import json
import os
import unittest
import tempfile
import itertools
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient
import main


class DomainTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, OPENAI_API_KEY="mock", AI_INVITE_CODE="x"*18))
        self.model = self.enterContext(patch.object(main, "ai", return_value="Mock response"))
        def simulate(prompt, data, maximum, schema=None):
            if schema == main.plan.TURN:
                return json.dumps({"follow_up": False, "question": f"Next question {len(data['history'])}?"})
            if schema == main.plan.REPORT:
                return json.dumps({"scores": dict.fromkeys(main.plan.CATEGORIES, 80), "summary":"Practice",
                                   "strengths": [], "gaps": [], "study_plan": [], "coding_review": []})
            return "Mock response"
        self.model.side_effect = simulate
        db = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(main.reviews, "DATABASE", str(Path(db) / "test.sqlite3")))
        # Domain tests exercise interview logic, not account quotas. Each start uses
        # an independent account; dedicated public-interview tests cover real quotas.
        owners = itertools.count()
        self.enterContext(patch.object(main.reviews, "user", side_effect=lambda request: "email:domain-" + str(next(owners))))
        self.enterContext(patch.object(main.reviews, "throttle"))
        self.client = self.enterContext(TestClient(main.app))
        self.client.headers["Authorization"] = "Bearer domain-test"
        self.data = dict(invite="x"*18, consent=True, duration=10)
        self.file = dict(filename="resume.txt", resume=base64.b64encode(b"Firmware engineer").decode())
        self.addCleanup(main.sessions.clear)

    def test_all_domains(self):
        for domain, (label, _) in main.DOMAINS.items():
            with self.subTest(domain=domain):
                self.model.reset_mock()
                data = dict(self.data, domain=domain)
                if domain == "resume":
                    data.update(self.file)
                response = self.client.post("/interview/start", json=data)
                self.assertEqual(response.status_code, 200)
                headers = {"Authorization": "Bearer "+response.json()["token"]}
                follow = self.client.post("/interview/answer", headers=headers,
                                          json={"answer":"I would trace the interrupt.", "domain":"other"})
                self.assertEqual(follow.status_code, 200)
                result = self.client.post("/interview/finish",headers=headers,json={})
                self.assertEqual(result.status_code, 200)
                self.assertEqual(self.model.await_count, 4 if domain=="resume" else 3)
                for call in self.model.await_args_list:
                    self.assertIn(label,call.args[0])
                self.assertEqual(self.model.await_args.args[1]["domain"],domain)

    def test_validation_and_compatibility(self):
        for extra in [{},{"domain":"unknown"},{"domain":"resume"},{"domain":"linux","filename":"oops.txt"}]:
            self.assertEqual(self.client.post("/interview/start",json={**self.data,**extra}).status_code,400)
        self.model.assert_not_awaited()
        for extra in [{},{"domain":"rtos"}]:
            start = self.client.post("/interview/start",json={**self.data,**self.file,**extra})
            self.assertEqual(start.status_code,200)
            self.assertEqual(self.model.await_args.args[1]["profile"], "Mock response")
            self.assertEqual(self.model.await_args.args[1]["domain"],extra.get("domain","resume"))

    def test_durations_and_caps(self):
        for minutes, cap in [(5,10),(10,10),(15,10),(30,20),(60,40)]:
            with self.subTest(minutes=minutes):
                data = dict(self.data, domain="rtos", duration=minutes)
                response = self.client.post("/interview/start", json=data).json()
                self.assertEqual(response["seconds"], minutes*60)
                auth = {"Authorization": "Bearer "+response["token"]}
                if minutes == 60:
                    session = main.sessions[response["token"]]
                    session["started"] -= 1800
                    self.assertEqual(self.client.post("/interview/mode", headers=auth, json={"mode":"theory"}).status_code,200)
                for n in range(1, cap+1):
                    turn = self.client.post("/interview/answer", headers=auth, json={"answer":"test"})
                    self.assertEqual(turn.json()["done"], n == cap)
                self.assertEqual(self.client.post("/interview/finish", headers=auth, json={}).status_code, 200)
        for invalid in [0, 20, 61, "60", True]:
            data = dict(self.data, domain="rtos", duration=invalid)
            self.assertEqual(self.client.post("/interview/start", json=data).status_code,400)

    def test_question_mix_and_experience(self):
        for company in ("all", *main.plan.COMPANIES):
            for level in main.plan.DIFFICULTIES:
                order = main.plan.rotation(company, level)
                slots = [main.plan.theory_slot(order, i) for i in range(40)]
                expected = ["common", "resume", "common", "scenario", "common",
                            "resume", "common", "scenario", "common", "resume"]
                self.assertEqual([s["kind"] for s in slots], expected * 4)
                self.assertEqual(len({s["topic"] for s in slots}), 40)
        invalid = dict(self.data, domain="mixed", experience="invalid")
        self.assertEqual(self.client.post("/interview/start", json=invalid).status_code, 400)
        for level, first in (("junior", "easy"), ("senior", "medium")):
            data = dict(self.data, domain="mixed", experience=level)
            token = self.client.post("/interview/start", json=data).json()["token"]
            session = main.sessions[token]
            self.assertEqual(session["context"]["experience"], level)
            self.assertEqual(session["history"][0]["difficulty"], first)

    def test_plan_and_midpoint(self):
        order = main.plan.rotation()
        slots = [main.plan.theory_slot(order,i) for i in range(10)]
        self.assertEqual([sum(s["difficulty"] == level for s in slots) for level in ("easy","medium","hard")],[5,3,2])
        self.assertEqual(sum(s["kind"] == "common" for s in slots),5)
        self.assertEqual(len({s["topic"] for s in slots}),10)
        started = self.client.post("/interview/start",json=dict(self.data,domain="rtos",duration=60)).json()
        auth = {"Authorization":"Bearer "+started["token"]}
        def post(path, **data):
            return self.client.post("/interview/"+path,headers=auth,json=data)
        self.assertEqual(post("mode",mode="coding").status_code,400)
        post("explain")
        calls = self.model.await_count
        self.assertIn("explanation",post("explain").json())
        self.assertEqual(self.model.await_count,calls)
        session = main.sessions[started["token"]]
        session["started"] -= 1800
        self.assertTrue(post("answer",answer="My theory answer").json()["await_mode"])
        self.assertEqual(post("mode",mode="coding").json()["question"],main.plan.TASKS[0])
        for task in main.plan.TASKS[1:]:
            self.assertEqual(post("answer",answer="C solution").json()["question"],task)
        self.assertTrue(post("answer",answer="C solution").json()["done"])
        card=post("finish").json()["scorecard"]
        self.assertEqual((card["score"],card["questions"],card["followups"]),(80,4,0))

    def test_probe_once_then_rotate(self):
        token=self.client.post("/interview/start",json=dict(self.data,domain="rtos")).json()["token"]
        auth={"Authorization":"Bearer "+token}
        self.model.side_effect=[json.dumps({"question":q,"follow_up":True})
                                for q in ("Which step?", "Which project?")]
        for i in range(2):
            self.assertEqual(self.client.post("/interview/answer",headers=auth,json={"answer":"I check it"}).status_code,200)
        history=main.sessions[token]["history"]
        self.assertTrue(history[1]["probe"])
        self.assertFalse(history[2]["probe"])
        self.assertEqual(history[2]["kind"],"resume")

    def test_target_company_catalog_and_session(self):
        self.assertEqual(len(main.plan.COMPANIES), 50)
        for company, profile in main.plan.COMPANIES.items():
            with self.subTest(company=company):
                response = self.client.post("/interview/start", json=dict(self.data, domain="rtos", company=company))
                self.assertEqual(response.status_code, 200)
                session = main.sessions[response.json()["token"]]
                self.assertEqual(session["context"]["company"], company)
                self.assertIn(session["history"][0]["topic"], profile["topics"])
                self.assertIn(company, self.model.await_args.args[0])
                self.assertIn(profile["records"], session["tasks"][0])
                self.assertTrue(any(topic in session["order"]["scenario"][0] for topic in profile["topics"]))
        for company in ("", "Unknown", ["Arm", "Cisco"]):
            result = self.client.post("/interview/start", json=dict(self.data, domain="rtos", company=company))
            self.assertEqual(result.status_code, 400)
        for extra in ({}, {"company": "all"}):
            response = self.client.post("/interview/start", json=dict(self.data, domain="rtos", **extra))
            session = main.sessions[response.json()["token"]]
            self.assertEqual(set(session["order"]["common"]), set(main.plan.FUNDAMENTALS))
            self.assertEqual(session["tasks"], main.plan.TASKS)
        self.assertIn("contiguous",main.plan.coding_tasks("Qualcomm")[1])
