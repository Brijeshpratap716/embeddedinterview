# EmbeddedInterview AI – private pilot

The existing GitHub Pages frontend remains static. Deploy this separate FastAPI service on an HTTPS Python host (for example Railway or Render) with a single always-on process:

    pip install -r requirements.txt
    uvicorn main:app --host 0.0.0.0 --port 8000 --workers 1

Set environment variables on the server only:
- OPENAI_API_KEY: dedicated OpenAI project key with usage monitoring and restricted permissions.
- INTERVIEW_INVITE_CODE: a random secret of at least 16 characters; share only with pilot testers.
- ALLOWED_ORIGINS: exact website origins (default embeddedinterview.com and www).
- TEXT_MODEL and REALTIME_MODEL: optional API model overrides.
- Use the host's PORT if required.

Set api in content/mock-interview-config.json to the HTTPS backend origin, rebuild the static site, and check /health. Do not put secrets in the public repository or browser. The UI deliberately stays disabled until configured.

Limits: 5/10/15-minute sessions, 5 MB resumes, ten paid starts per day per running process, and invite gate. Server sends a hangup at expiry and on finish. This is a single-instance pilot, not a production billing system: counters and timers reset on restart; provider hangup errors or host shutdown can leave sessions running. Add durable quotas, authentication, server-owned event capture, rate limiting at the edge, hard spend controls where available, and payment integration before public rollout. Client transcript is not tamper-proof and may miss a final partial answer. AI feedback is practice only. No raw audio/resume is stored by this app; the provider receives them and its data policies apply. Review consent/privacy terms and set provider data controls before opening the pilot.

Manual checks: disabled page without config; invalid invite; missing consent; PDF/DOCX/TXT; microphone deny; natural pauses; cross-questions; mute/unmute; timer and end; report; reload/disconnect; expired session; mobile Safari/Chrome. Verify provider account model access and actual costs. No live API credentials are included.

API docs: https://developers.openai.com/api/docs/guides/voice-webrtc?voice-api=realtime and https://developers.openai.com/api/docs/guides/file-inputs

## Personal ChatGPT subscription mode

The website also offers a no-API-key personal practice entry point. It generates a role-specific interview prompt entirely in the browser, lets the user copy it, and opens ChatGPT in a separate tab. The user attaches the resume and starts Voice in ChatGPT, if available. This is a manual handoff, not embedded OAuth or an API integration. No subscription credentials are collected and no paid API calls are made by this entry point. It does not guarantee unlimited usage, exact duration, or voice availability.

For direct hosted integration, request approval at https://openai.com/form/sign-in-with-chatgpt-interest/ for sign-in and ChatGPT plan use. See https://developers.openai.com/siwc/quickstart and https://openai.com/policies/sign-in-with-chatgpt-terms/. Do not reuse ChatGPT browser cookies, credentials, or another app's client ID. Each user must authorize their own eligible plan; requests must originate in a user-controlled runtime. Do not persist plan tokens on a managed server, share the owner's plan with visitors or require payment to use plan usage. Confirm the approved hosted architecture and supported inference endpoints before implementing OAuth. Realtime audio entitlement is not confirmed; the handoff mode does not use the Realtime API.
