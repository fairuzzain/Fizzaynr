# Creator Studio dashboard (Nexabot)

A one-page studio dashboard (dashboard, video/image/voice/music generators, Auto Content with
93 templates, credits, API keys) that runs on sample data by itself and on your real Nexabot
account when opened through the local bridge.

```bash
python tools/nexabot-dashboard/server.py
```

Then open http://127.0.0.1:8787. The bridge reads `NEXABOT_API_KEY` from `.env` (or the
Motion_as_kit key file), keeps it server-side, and forwards only the Nexabot paths the page uses
(credit, modes, jobs, download, generate). Generating spends real credits.
