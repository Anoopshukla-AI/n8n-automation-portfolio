# n8n Automation Portfolio

Five business workflows + two shared infrastructure workflows for n8n,
showing production patterns: structured logging, global error handling,
HMAC webhook auth, deterministic rules over AI, partial-success handling.

**Honest status:** portfolio / starter kit. Workflows are designed and
documented; re-export from your n8n instance after import (credential IDs
and error-workflow references are placeholders by design). No uptime,
throughput, or "70% automation" claims — measure on your own instance.
See [HARSH-BUYER-EVALUATION.md](HARSH-BUYER-EVALUATION.md) for known limits.

## Workflows
| File | What it does | Entry |
|---|---|---|
| workflows/00_shared_error_handler.json | Severity triage → Slack/PagerDuty/audit sheet | Error Trigger |
| workflows/00_shared_logger.json | Structured log envelope → Sheets + Slack | Execute Workflow |
| workflows/01_lead_enrichment.json | Validate → enrich (Clearbit/Hunter) → score → tier alert | POST /v1/leads/ingest |
| workflows/02_ai_email_responder.json | Classify → rules gate → draft/reply or human review | Gmail poll |
| workflows/03_crm_sync.json | HMAC-verified contact sync → HubSpot + Sheets, HTTP 207 partial | POST /v1/crm/events |
| workflows/04_support_ticket_classifier.json | Pre-signals + AI classify → SLA, Notion, Slack routing | POST /v1/support/tickets |
| workflows/05_etl_pipeline.json | Daily metrics, per-source quality flags, report | Schedule |

## Quick start (15 min)
```bash
cp .env.example .env   # fill secrets; openssl rand -hex 32
docker compose up -d   # n8n at http://localhost:5678
python3 tests/validate_workflows.py workflows/*.json payloads/*.json
```
Then follow [docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md): create credentials,
import shared workflows first, assign credentials, smoke-test with
[payloads/sample_webhook_payloads.json](payloads/sample_webhook_payloads.json).

## Docs
- [Setup](docs/SETUP_GUIDE.md) · [Security & idempotency](docs/SECURITY_AND_IDEMPOTENCY.md)
- [Runbooks](docs/RUNBOOKS.md) · [Scalability](docs/SCALABILITY.md)

## Costs & dependencies (per run, approx)
Clearbit/Hunter: paid APIs, per-lookup pricing. OpenAI: classify on
gpt-4o-mini, replies on gpt-4o — check current pricing; budget per 100
emails/tickets before enabling auto-send. Google Sheets/HubSpot/Notion/
Slack/PagerDuty accounts required as listed in the setup guide.

## Safety defaults
Email responder: start in human-review/draft mode; enable auto-send only
per intent after reviewing an eval set. Webhooks: set WEBHOOK_SECRET,
restrict CORS origins, add rate limiting at your reverse proxy.

MIT — see [LICENSE](LICENSE). Built by Anoop Shukla.
