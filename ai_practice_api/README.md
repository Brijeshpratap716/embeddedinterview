# EmbeddedInterview AI practice (invite-only pilot)

Adds AI code evaluation and a low-cost, turn-based voice mock interview. The existing compiler, sample/hidden checks, problem bank, priorities, solution guides, and local editor drafts are preserved. AI evaluation does not mark problems solved or override compiler results.

## Deploy

Deploy this folder to an HTTPS Python host, e.g. Railway or Render. Install requirements and run a **single** process:

    pip install -r requirements.txt
    uvicorn main:app --host 0.0.0.0 --port 8000 --workers 1

Use the host's PORT where required. Set server-only environment variables:
- OPENAI_API_KEY: dedicated paid API project key, never committed or sent to browsers.
- AI_INVITE_CODE: random secret of at least 16 characters; only share with pilot testers.
- TEXT_MODEL: defaults to gpt-6-luna; confirm model access.
- DAILY_AI_REQUESTS: defaults to 100 for interview-related model calls. Code reviews have no daily cap; per-network throttling and concurrent-review limits remain.
- GUEST_DAILY_STARTS: defaults to 10 guest interview starts per UTC day across the site; guests can choose 5 or 10 minutes, up to two starts per network per day. Signed-in allowances are separate. The existing global model-call cap still applies.
- ALLOWED_ORIGINS: comma-separated exact origins; default website and www.

Set the HTTPS service origin in content/ai-practice-config.json, rebuild and deploy the static website. Without configuration the controls remain disabled. Verify /health, use real credentials only on the host, and measure token usage before expanding the pilot.

## Features

Coding: click AI review to immediately submit the current code after the adjacent disclosure; Run tests is optional. The reviewer receives the exact code, language, problem and reference, plus the latest browser test output only when the exact code/language matches. It estimates complexity, gives 4 rubric scores (40/20/20/20), three short feedback sentences and a commented suggested solution. The backend calculates the total. Test observations are client-reported and not trusted as proof; compilation remains separate. No server-side execution of submitted C/C++.

Interview: upload text PDF (max 10 pages), DOCX or TXT, max 2 MB; choose role/duration and optionally JD. The server extracts text and builds a technical profile. Browser speech synthesis reads questions; speech recognition transcribes answers where supported. The user can edit the transcript and explicitly submit, or type instead. The server keeps history, asks adaptive follow-ups, limits duration/turn count and produces a report. It is not full-duplex Realtime audio. Browser audio processing may be remote; review data terms and consent. Scanned PDFs need OCR elsewhere.

The default model is billed by API tokens, not ChatGPT Plus/Pro. See https://developers.openai.com/api/docs/models/gpt-6-luna . For illustration, 2,000 input + 1,000 output tokens cost $0.0007 at published uncached rates; reasoning and longer context may increase costs. Costs are not guaranteed.

## Limitations and launch checklist

Private pilot only. Account sessions persist in reviews.sqlite3 on the mounted volume for up to 30 days. Invite sessions last one hour. Active mock interviews and in-memory rate limits reset on restart. Add rate limits at the edge, per-user quotas, spending controls, logging without content, and payments before public launch. Browser speech and AI feedback need end-to-end testing. Review text parsing resource limits, data retention and regional privacy requirements. Do not use personal ChatGPT subscription credentials as a server API. No actual API requests or voice tests are performed in CI.

Smoke test: invalid invite, missing consent, disabled configuration, correct score aggregation, test-output snapshot behavior, invalid model response, PDF/DOCX/TXT resume, unsupported mic fallback, timer, follow-up, report and discard. Verify a correct alternative algorithm and wrong answer with failed tests.
