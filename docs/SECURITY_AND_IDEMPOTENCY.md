# Security & Idempotency — required hardening before production

## Webhooks
- 03 CRM sync already verifies HMAC-SHA256 with constant-time compare.
  Add replay protection: reject timestamps older than 5 min, store nonce.
- 01 Lead ingest and 04 Ticket ingest MUST get the same HMAC gate (or
  header auth) before public exposure; remove `allowedOrigins: "*"` and
  allowlist your form domain. Add reverse-proxy rate limiting.
- Never pass API keys in URL query strings (Hunter): use header auth
  credential; query strings land in logs/proxies.
- Rotate WEBHOOK_SECRET on both sides together; never log it.

## Idempotency (keys alone are not dedup)
Generating a SHA-256 key does nothing until it is checked. Required:
1. Lookup key in store (Postgres unique index preferred; Sheets lookup
   acceptable at low volume) BEFORE enrichment/side effects.
2. If found: return original result, no second alert/row/email.
3. If new: insert key + status=processing, then process, mark done.
Apply to: lead ingest (email+source), CRM events (event id), tickets
(client-supplied ticket id), ETL (reportDate unique), email responder
(message id — Gmail labels/processed store).

## AI safety
- Deterministic rules override AI (already in 02/04) — keep.
- Default email mode = draft + human approve; auto-send allowlist by
  intent with confidence threshold, reviewed weekly.
- Strip/flag PII in logs; log envelope should not carry full email bodies.

## Credentials
Placeholder IDs in exports are intentional. Create named credentials in
n8n, assign after import, then re-export from your instance for backups.
