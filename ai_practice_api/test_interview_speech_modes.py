"""Exercise the interview audio routes without a microphone or paid API calls."""
import asyncio
import base64
import json
import os
import sqlite3
import time
import unittest
from unittest.mock import patch

import httpx
from fastapi.testclient import TestClient
import main


class Upstream:
    def __init__(self,*a,**kw):self.events=asyncio.Queue();self.n=0
    async def __aenter__(self):return self
    async def __aexit__(self,*a):pass
    async def send(self,msg):
        m=json.loads(msg)
        if m['type']=='session.update':
            t=m['session']['audio']['input']['transcription']
            assert t['delay']=='high'
            assert t['model']=='gpt-live-transcribe' and 'mutex' in t['keywords'] and 'integer' in t['keywords']
            await self.events.put(dict(type='session.updated'))
        elif m['type']=='input_audio_buffer.append':
            self.n+=len(base64.b64decode(m['audio']))
            if self.n==3200:await self.events.put(dict(type='conversation.item.input_audio_transcription.delta',delta='mutex'))
        else:
            assert self.n==48000
            await self.events.put(dict(type='conversation.item.input_audio_transcription.completed',transcript='mutex integer'))
    async def recv(self):return json.dumps(await self.events.get())

class InterviewSpeech(unittest.TestCase):
    def test_question_vocabulary(self):
        for question, target in [("How do tasks synchronize?", "counting semaphore"),
                                 ("Describe integer overflow.", "uint16_t"),
                                 ("Explain a serial bus.", "SCL"),
                                 ("Explain virtual memory.", "page table")]:
            hints = main.speech_hints({"history": [{"question": question}]})
            self.assertIn(target, hints["keywords"])
            self.assertLessEqual(len(hints["keywords"]), 32)

    def test_shared_budget(self):
        s = dict(ai_audio=True, busy=False, history=[{'question': 'What is a mutex?'}],
                 deadline=time.monotonic()+300, question_cap=10, duration=5)
        client_class = httpx.AsyncClient

        def recorded(request):
            data = request.read()
            for field in (b'gpt-transcribe', b'keywords[]', b'integer', b'mutex', b'languages[]'):
                self.assertIn(field, data)
            return httpx.Response(200, json={'text': 'integer'})

        con = sqlite3.connect(":memory:", check_same_thread=False)
        self.addCleanup(con.close)
        con.execute("CREATE TABLE usage(day TEXT, owner TEXT, calls INTEGER, UNIQUE(day,owner))")
        self.enterContext(patch.object(main.reviews, "db", lambda: con))
        self.enterContext(patch.dict(os.environ, ALLOWED_ORIGINS='https://embeddedinterview.com', OPENAI_API_KEY='mock', AI_INVITE_CODE='a'*16))
        self.enterContext(patch.dict(main.sessions, mock=s))
        self.enterContext(patch.object(main, 'STT_DAILY', 2))
        self.enterContext(patch.object(main, 'ws_connect', Upstream))
        self.enterContext(patch.object(httpx, 'AsyncClient',
            lambda **kw: client_class(transport=httpx.MockTransport(recorded), **kw)))
        client = TestClient(main.app)
        self.addCleanup(client.close)
        path='/interview/transcribe/live'
        headers={'origin':'https://embeddedinterview.com'}
        def post():
            return client.post('/interview/transcribe',headers={'Authorization':'Bearer mock','Content-Type':'application/octet-stream'},content=b'a'*32000)
        with client.websocket_connect(path,headers=headers) as sock:
            sock.send_text('bad')
            assert sock.receive_json()['status']==401
        with client.websocket_connect(path,headers=headers) as sock:
            sock.send_text('mock')
            assert sock.receive_json()['type']=='ready'
            assert post().status_code==409
            for i in range(15):sock.send_bytes(b'a'*3200)
            assert sock.receive_json()['text']=='mutex'
            sock.send_text('stop')
            assert sock.receive_json()['text']=='mutex integer'
            sock.receive()
        assert not s['transcribing'] and s['audio_seconds']==1
        assert post().json()['text']=='integer'
        assert s['audio_seconds']==2
        assert post().status_code==429
        with client.websocket_connect(path,headers=headers) as sock:
            sock.send_text('mock');assert sock.receive_json()['type']=='ready'
            sock.send_bytes(b'a'*3200)
            assert sock.receive_json()['status']==429
            sock.receive()
        assert not s['transcribing']


class VoiceStream:
    def __init__(self):
        self.request = None

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        pass

    async def send(self, data):
        self.request = json.loads(data)["response"]

    async def __aiter__(self):
        yield json.dumps({"type": "response.output_audio.delta",
                          "delta": base64.b64encode(b"pcm!").decode()})
        yield json.dumps({"type": "response.done", "response": {"status": "completed"}})


class InterviewVoice(unittest.TestCase):
    def test_interviewer_audio(self):
        session = {"history": [{"question": "Explain a mutex."}], "busy": False,
                   "question_cap": 10, "deadline": time.monotonic() + 60}
        stream = VoiceStream()
        self.enterContext(patch.dict(main.sessions, demo=session))
        self.enterContext(patch.dict(os.environ, OPENAI_API_KEY="mock", AI_INVITE_CODE="a"*16,
                                     ALLOWED_ORIGINS="https://embeddedinterview.com"))
        self.enterContext(patch.object(main, "VOICE_DAILY", 100))
        reserve = self.enterContext(patch.object(main, "reserve_voice"))
        self.enterContext(patch.object(main, "ws_connect", return_value=stream))
        client = TestClient(main.app)
        self.addCleanup(client.close)
        headers = {"origin": "https://embeddedinterview.com"}
        with client.websocket_connect("/interview/voice", headers=headers) as socket:
            socket.send_json({"token": "unknown", "kind": "question"})
            self.assertEqual(socket.receive_text(), "unavailable")
        reserve.assert_not_called()
        with client.websocket_connect("/interview/voice", headers=headers) as socket:
            socket.send_json({"token": "demo", "kind": "question", "text": "ignored"})
            self.assertEqual(socket.receive_bytes(), b"pcm!")
            self.assertEqual(socket.receive_text(), "done")
        reserve.assert_called_once()
        self.assertEqual(stream.request["audio"]["output"]["voice"], "cedar")
        self.assertEqual(stream.request["input"][0]["content"][0]["text"], "Explain a mutex.")
