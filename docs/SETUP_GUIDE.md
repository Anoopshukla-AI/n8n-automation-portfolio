# Setup Guide (corrected)

Prereqs: Docker, or n8n >= 1.0 self-hosted/Cloud. Postgres for anything
beyond dev (compose file included). No N8N_BASIC_AUTH_* (deprecated) —
use n8n user management.

1. `cp .env.example .env`, fill every value (`openssl rand -hex 32` for secrets).
2. `docker compose up -d`, open http://localhost:5678, create owner account.
3. Create credentials with exact names: Google Sheets OAuth2 (share sheets
   with the account), OpenAI API, Slack bot (`chat:write`), Gmail OAuth2,
   HubSpot Private App, Clearbit, Notion, Stripe, SMTP. Hunter key goes in
   a header-auth credential, not the URL.
4. Create sheets/tabs + Notion DB + Slack channels per workflow needs
   (columns listed in each workflow's sink nodes).
5. Validate: `python3 tests/validate_workflows.py workflows/*.json`
6. Import order: 00 error handler, 00 logger, then 01-05. Set each business
   workflow's error workflow to the imported handler (by ID in UI).
7. Assign credentials on warning nodes; replace placeholder IDs.
8. Smoke test with payloads/sample_webhook_payloads.json (valid, invalid,
   duplicate cases). Verify Sheets rows + Slack + execution graph.
9. Activate shared first, then business. Keep email responder in
   human-review mode until eval-reviewed.
