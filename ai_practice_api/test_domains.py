import base64
import os
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
import main


class DomainTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, OPENAI_API_KEY="mock", AI_INVITE_CODE="x"*18))
        self.model = self.enterContext(patch.object(main, "ai", return_value="Mock response"))
        self.client = self.enterContext(TestClient(main.app))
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
                for n in range(1, cap+1):
                    turn = self.client.post("/interview/answer", headers=auth, json={"answer":"test"})
                    self.assertEqual(turn.json()["done"], n == cap)
                self.assertEqual(self.client.post("/interview/finish", headers=auth, json={}).status_code, 200)
        for invalid in [0, 20, 61, "60", True]:
            data = dict(self.data, domain="rtos", duration=invalid)
            self.assertEqual(self.client.post("/interview/start", json=data).status_code,400)
