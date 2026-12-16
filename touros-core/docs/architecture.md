# TOUROS architecture decisions

## Organization
Archon (human CEO) -> Sophia (AI Managing Director) -> department leads and specialists. Sophia coordinates all 13 specialists. Logos leads Marketing and coordinates Ereuna, Nibras, Eikona, Zayyan, Siraj, Nami and Bayan. Proodos, Rifq, Tibyan, Mizan and Genosis report directly to Sophia.

## Deployment topology
- Android client: planned; not included in this backend starter.
- FastAPI API: persistent cloud container target; local development first.
- PostgreSQL: Supabase managed database target.
- Supabase Auth: user identity and JWT issuer.
- Worker: separate persistent worker for durable task execution in a later phase.
- Scheduler: managed scheduler or durable workflow service; no in-process timers for durable work.
- Object storage: approved knowledge assets and generated files.

## Control flow
Archon -> Sophia -> Logos (marketing) or business-support specialist -> review/QC -> explicit human approval when required. Publication and consequential actions are never authorized by silence.

## Execution model
Use asynchronous tasks with durable state. Each agent run should be idempotency-aware and linked to tenant, task, agent, provider/model, timestamps, token usage and outcome. Long-running work must not execute inside an HTTP request.

## Data authority
Operational product, price, seat, itinerary, booking and payment facts must come from approved business records/connectors. Model-generated guesses are never authoritative.
