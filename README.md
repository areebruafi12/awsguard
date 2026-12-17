# AWSGuard | Cloud Security Guardian

A B.Tech final-year project by Mohammad Areeb Ruafi and collaborators. AWSGuard explored how a Chrome extension and a FastAPI backend could help AWS learners understand security events, account activity, and risky console settings.

This repository is a **read-only portfolio edition**. It preserves the event and summary response shapes from the original backend and includes the original browser warning patterns for reference. The API runs on synthetic events only and never connects to an AWS account. The warning patterns are not a standalone Chrome extension.

## Run locally

```sh
python -m pip install -r requirements.txt
python -m uvicorn demo:app --host 127.0.0.1
```

Open [the local interactive API docs](http://127.0.0.1:8000/docs). No credentials, Redis server, or AI account are required.

| Endpoint | What it shows |
| --- | --- |
| `GET /status` | Whether the API is in sample-data mode |
| `GET /events` | Recent synthetic security events and illustrative risk scores |
| `GET /threat-summary` | Counts by event category and highest sample activity level |

## How it fits the original project

The original prototype used a Chrome sidebar, FastAPI, AWS CloudTrail, Redis, and Google Gemini. In this edition, a small JSON fixture replaces the external services so anyone can inspect the reporting API without connecting an account. Sample risk and cost values are illustrative, not measured results.

This edition does not include credential onboarding, live polling, agentic workflows, or attack simulation. Live integrations and the complete browser-extension flow were not verified. No live deployment is provided.

## Check the demo

```sh
python -m unittest -v
```
