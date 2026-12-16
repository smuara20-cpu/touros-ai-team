# TOUROS AI TEAM — KPI Framework v1.0

## Policy

Numeric targets are deliberately unset. TOUROS first collects a representative, validated baseline from actual business operations. A target may only be proposed after the baseline period, metric definition, data quality, sample size and business context have been reviewed and approved by Archon or an authorized human.

Every KPI record must retain its owner, formula, unit, cadence, source of truth, period, freshness, sample size and validation status. Missing or stale data is reported as unavailable/stale, never fabricated.

## KPI catalogue

| Owner | KPI | Definition / calculation | Cadence | Authoritative source |
|---|---|---|---|---|
| Sophia — AI Managing Director | Task completion | Completed eligible tasks / all eligible tasks × 100 | Weekly | Task records and status history |
| Sophia | SLA attainment | Tasks completed by deadline / tasks with deadline × 100 | Weekly | Task records and status history |
| Sophia | Orchestration error rate | Confirmed orchestration-error tasks / processed tasks × 100 | Weekly | Agent runs, reviews, audit events |
| Logos — AI Marketing Manager | Marketing delivery completion | Accepted marketing deliverables on time / eligible deliverables × 100 | Monthly | Marketing tasks and review decisions |
| Ereuna — Research Intelligence | Research accuracy | Verified factual claims / factual claims checked × 100 | Monthly | Research evidence and Nibras review |
| Ereuna | Insight acceptance | Accepted actionable insights / insights submitted × 100 | Monthly | Research tasks and review decisions |
| Bayan — Content Strategist | Content output | Count of eligible content drafts submitted | Weekly | Content records and task records |
| Bayan | Content quality acceptance | Drafts accepted without major revision / drafts reviewed × 100 | Monthly | Content review and approval records |
| Nibras — Quality Control | Content factual error rate | Confirmed factual errors / factual claims reviewed × 100 | Monthly | QC findings and content review records |
| Nibras | Policy compliance | Items passing all applicable checks / items reviewed × 100 | Monthly | QC checklist and audit records |
| Siraj — Video Producer | Video output acceptance | Video deliverables accepted / video deliverables reviewed × 100 | Monthly | Video task and review records |
| Zayyan — Graphic Designer | Design output acceptance | Design deliverables accepted / design deliverables reviewed × 100 | Monthly | Design task and review records |
| Eikona — Social Media Manager | Social reach | Platform-reported unique reach | Weekly | Official social platform analytics |
| Eikona | Engagement rate | Engagements / reach × 100, with consistent agreed definition | Weekly | Official social platform analytics |
| Eikona | Social-attributed leads | Count of leads with validated social attribution | Weekly | CRM attribution records |
| Nami — Digital Marketing Manager | CPL | Paid media spend / valid attributed leads | Monthly | Ad platforms and CRM attribution |
| Nami | CAC | Approved acquisition cost / new attributed customers | Monthly | Finance ledger, ad platforms, CRM |
| Nami | ROAS | Attributed revenue / paid media spend | Monthly | Finance ledger and ad platform attribution |
| Proodos — Sales & CRM | Lead qualification | Qualified leads / leads assessed × 100 | Weekly | CRM lifecycle |
| Proodos | Lead-to-booking conversion | Bookings from eligible leads / eligible leads × 100 | Monthly | CRM and booking system |
| Rifq — Customer Experience | First response time | Median qualifying first-response time | Weekly | Customer service conversation logs |
| Rifq | Resolution rate | Resolved eligible cases / eligible cases closed × 100 | Monthly | Customer service case records |
| Tibyan — Travel Operations | Booking accuracy | Bookings without material error / bookings checked × 100 | Per departure | Booking records and operations QC |
| Tibyan | Document accuracy | Documents passing authorized checklist / documents checked × 100 | Per departure | Document checklist and authorized verification |
| Mizan — Finance & Administration | Reconciliation accuracy | Matched transactions / transactions reconciled × 100 | Monthly | Finance ledger and bank/payment evidence |
| Mizan | Financial report accuracy | Validated report line items / report line items sampled × 100 | Monthly | Finance ledger and review records |
| Genosis — Business Intelligence | Dashboard data accuracy | Metrics matching source of truth / metrics sampled × 100 | Monthly | Dashboard lineage and source systems |
| Genosis | Report delivery timeliness | Reports delivered by due date / reports due × 100 | Monthly | Report registry and delivery logs |

## Metric interpretation rules

- **SLA:** each task type must have an approved service window; no universal SLA is assumed.
- **Error rate:** count only confirmed errors, classify severity, and preserve the denominator and review sample.
- **Content quality:** distinguish minor edits from major revisions using an approved rubric.
- **Reach and engagement:** use platform-specific definitions and do not compare incompatible metrics as if identical.
- **CPL/CAC/ROAS:** define attribution window, included cost components, refunds/cancellations treatment and revenue recognition before reporting.
- **Response time:** report median and, where useful, percentile distribution; exclude periods only under an approved service-hours policy.
- **Booking/document accuracy:** only count checks performed against the current authorized checklist.
- **Dashboard accuracy:** test displayed metrics against the authoritative source, not against another derived dashboard.

## Baseline and target-setting procedure

1. Confirm KPI definition, formula, owner, source, cadence and exclusions.
2. Collect sufficient actual observations across a representative period.
3. Validate freshness, completeness, duplicates, attribution, sample size and lineage.
4. Record the baseline period, value, sample size, method and reviewer.
5. Review the baseline with the relevant department owner and Archon/authorized human.
6. Approve a target and target direction (`gte`, `lte`, or `eq`) with rationale and effective date.
7. Review targets periodically; never silently rewrite historical definitions or baselines.

## Dashboard presentation

Show current value, baseline, approved target (only after approval), period-over-period change, freshness, sample size, data-quality state and source link. If a baseline or source is missing, display `Belum tersedia` / `Data belum tervalidasi` rather than a fabricated score.
