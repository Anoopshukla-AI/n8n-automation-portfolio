# Scalability (guidance, not measured benchmarks)
No throughput numbers are claimed — benchmark on your instance.
- Queue mode (Redis + workers + Postgres) is the main scaling lever;
  webhook ack stays fast only if respond node is early or responseMode
  is immediate with async processing — verify per workflow.
- Parallel API branches: total wait ~= slowest branch; watch double-
  execution when branches merge (use a Merge node, test with payloads).
- Retries: 3 tries, backoff 1.5-5s per API; add throttling for HubSpot.
- Prune executions (EXECUTIONS_DATA_PRUNE, MAX_AGE=72h); move logs from
  Sheets to Postgres/BigQuery beyond ~50k rows/month.
- Costs: compute from current provider pricing x your volume; classify
  with mini models, reserve large models for generation.
