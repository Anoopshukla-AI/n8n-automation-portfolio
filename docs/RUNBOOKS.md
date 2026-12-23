# Runbooks (summary — expand per workflow)
General: traceId from Slack alert -> search application_logs -> open n8n
execution -> failing node input -> credentials first (most failures).
- Lead: validation/disposable rejections are normal; Clearbit 402=billing,
  422=not found, 429=rate limit; Sheets 403=re-auth + share sheet.
- Email: LOOP_GUARD discards are correct; OpenAI 429 -> mini model + wait;
  Gmail OAuth: re-auth in credentials (tokens do not simply expire in
  7 days unless the Google app is in testing mode).
- CRM: AUTH_ERROR = secret mismatch/missing signature; HubSpot 409 =
  already exists (success); partial sync rows flagged FAILED in Sheets,
  replay original payload after fix.
- Tickets: AI parse failure still routes P3 general; Notion 400 = select
  option missing; P1 gate compares exact `P1_critical`.
- ETL: DEGRADED still reports with caveat; FAILED sends alert only;
  check timezone on schedule trigger; re-run same date must not duplicate.
