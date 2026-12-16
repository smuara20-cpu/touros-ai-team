-- TOUROS AI TEAM — KPI framework v1
-- Targets intentionally remain NULL until a validated operational baseline exists.

create table if not exists public.kpi_definitions (
  id uuid primary key default gen_random_uuid(),
  code text not null unique,
  owner_agent_code text not null,
  department text not null,
  name text not null,
  description text not null,
  formula text not null,
  unit text not null,
  cadence text not null check (cadence in ('daily','weekly','monthly','per_departure','quarterly')),
  source_of_truth text not null,
  target_value numeric,
  target_operator text check (target_operator is null or target_operator in ('gte','lte','eq')),
  baseline_required boolean not null default true,
  active boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check ((target_value is null and target_operator is null) or (target_value is not null and target_operator is not null))
);

create table if not exists public.kpi_baselines (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null references public.tenants(id) on delete cascade,
  kpi_definition_id uuid not null references public.kpi_definitions(id) on delete restrict,
  period_start date not null,
  period_end date not null,
  baseline_value numeric not null,
  sample_size integer,
  methodology text not null,
  source_reference text,
  validated_by uuid references auth.users(id),
  validated_at timestamptz,
  created_at timestamptz not null default now(),
  check (period_end >= period_start),
  unique (tenant_id, kpi_definition_id, period_start, period_end)
);

create table if not exists public.kpi_observations (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null references public.tenants(id) on delete cascade,
  kpi_definition_id uuid not null references public.kpi_definitions(id) on delete restrict,
  period_start date not null,
  period_end date not null,
  value numeric not null,
  numerator numeric,
  denominator numeric,
  sample_size integer,
  source_reference text not null,
  freshness_at timestamptz,
  quality_status text not null default 'unverified'
    check (quality_status in ('unverified','validated','partial','stale','rejected')),
  notes text,
  recorded_by uuid references auth.users(id),
  recorded_at timestamptz not null default now(),
  check (period_end >= period_start),
  check (denominator is null or denominator <> 0)
);

create index if not exists kpi_baselines_tenant_period_idx
  on public.kpi_baselines(tenant_id, period_start desc);
create index if not exists kpi_observations_tenant_period_idx
  on public.kpi_observations(tenant_id, period_start desc);
create index if not exists kpi_observations_definition_idx
  on public.kpi_observations(kpi_definition_id, period_start desc);

alter table public.kpi_definitions enable row level security;
alter table public.kpi_baselines enable row level security;
alter table public.kpi_observations enable row level security;

create policy "authenticated can read KPI definitions" on public.kpi_definitions
for select to authenticated using (true);
create policy "tenant members can read KPI baselines" on public.kpi_baselines
for select to authenticated using (public.is_tenant_member(tenant_id));
create policy "tenant members can read KPI observations" on public.kpi_observations
for select to authenticated using (public.is_tenant_member(tenant_id));

-- KPI writes are intentionally backend-controlled; no direct client mutation policies.

insert into public.kpi_definitions
(code, owner_agent_code, department, name, description, formula, unit, cadence, source_of_truth)
values
('SOPHIA_TASK_COMPLETION','SOPHIA','executive','Task completion rate','Persentase task valid yang diselesaikan dalam periode.','completed eligible tasks / all eligible tasks * 100','percent','weekly','tasks and task status history'),
('SOPHIA_SLA','SOPHIA','executive','SLA attainment','Persentase task selesai sebelum atau pada deadline.','tasks completed on or before due_at / tasks with due_at * 100','percent','weekly','tasks and task status history'),
('SOPHIA_ERROR_RATE','SOPHIA','executive','Orchestration error rate','Persentase task dengan kesalahan orkestrasi terkonfirmasi.','confirmed orchestration-error tasks / processed tasks * 100','percent','weekly','agent_runs, task reviews and audit_events'),
('EREUNA_RESEARCH_ACCURACY','EREUNA','marketing','Research accuracy','Proporsi klaim riset yang lolos verifikasi sumber.','verified factual claims / factual claims checked * 100','percent','monthly','research evidence and Nibras review'),
('EREUNA_INSIGHT_ACCEPTANCE','EREUNA','marketing','Research insight acceptance','Proporsi insight yang diterima Logos/Archon untuk digunakan.','accepted actionable insights / insights submitted * 100','percent','monthly','research tasks and review decisions'),
('BAYAN_CONTENT_OUTPUT','BAYAN','marketing','Content output','Jumlah draft konten yang diserahkan sesuai brief.','count of eligible content drafts submitted','count','weekly','content_items and task records'),
('BAYAN_CONTENT_QUALITY','BAYAN','marketing','Content quality acceptance','Proporsi draft yang lolos review tanpa revisi mayor.','drafts accepted without major revision / drafts reviewed * 100','percent','monthly','content review and approval records'),
('NIBRAS_CONTENT_ERROR_RATE','NIBRAS','marketing','Content factual error rate','Tingkat kesalahan fakta yang ditemukan pada konten yang diperiksa.','confirmed factual errors / factual claims reviewed * 100','percent','monthly','QC findings and content review records'),
('NIBRAS_POLICY_COMPLIANCE','NIBRAS','marketing','Policy compliance rate','Proporsi item yang memenuhi checklist brand, safety, dan policy.','items passing all applicable checks / items reviewed * 100','percent','monthly','QC checklist and audit records'),
('SIRAJ_VIDEO_ACCEPTANCE','SIRAJ','marketing','Video output acceptance','Proporsi video yang diterima sesuai brief dan spesifikasi.','video deliverables accepted / video deliverables reviewed * 100','percent','monthly','video task and review records'),
('ZAYYAN_DESIGN_ACCEPTANCE','ZAYYAN','marketing','Design output acceptance','Proporsi desain yang diterima sesuai brief dan brand system.','design deliverables accepted / design deliverables reviewed * 100','percent','monthly','design task and review records'),
('EIKONA_SOCIAL_REACH','EIKONA','marketing','Social reach','Jangkauan unik konten pada kanal yang terhubung.','platform-reported unique reach for the selected period','count','weekly','official social platform analytics'),
('EIKONA_ENGAGEMENT_RATE','EIKONA','marketing','Social engagement rate','Rasio engagement berdasarkan definisi platform/metode yang disetujui.','engagements / reach * 100 (method must be consistent)','percent','weekly','official social platform analytics'),
('EIKONA_SOCIAL_LEADS','EIKONA','marketing','Social-attributed leads','Jumlah lead dengan atribusi kanal sosial yang tervalidasi.','count of leads with validated social source attribution','count','weekly','CRM attribution records'),
('NAMI_CPL','NAMI','marketing','Cost per lead','Biaya kampanye berbayar dibagi lead valid teratribusi.','paid media spend / valid attributed leads','currency','monthly','ad platform spend and CRM attribution'),
('NAMI_CAC','NAMI','marketing','Customer acquisition cost','Biaya akuisisi yang disepakati dibagi pelanggan baru teratribusi.','approved acquisition cost / new attributed customers','currency','monthly','finance ledger, ad platforms and CRM'),
('NAMI_ROAS','NAMI','marketing','Return on ad spend','Pendapatan teratribusi dibagi belanja iklan, dengan jendela atribusi konsisten.','attributed revenue / paid media spend','ratio','monthly','finance ledger and ad platform attribution'),
('PROODOS_LEAD_QUALIFICATION','PROODOS','sales','Lead qualification rate','Proporsi lead yang memenuhi kriteria kualifikasi resmi.','qualified leads / leads assessed * 100','percent','weekly','CRM lead lifecycle'),
('PROODOS_CONVERSION','PROODOS','sales','Lead-to-booking conversion','Proporsi lead valid yang menjadi booking sesuai definisi funnel.','bookings from eligible leads / eligible leads * 100','percent','monthly','CRM and booking system'),
('RIFQ_FIRST_RESPONSE','RIFQ','customer_experience','First response time','Median waktu dari pesan masuk hingga respons pertama yang memenuhi standar.','median(first qualifying response timestamp - inbound timestamp)','minutes','weekly','WhatsApp/customer service conversation logs'),
('RIFQ_RESOLUTION_RATE','RIFQ','customer_experience','Resolution rate','Proporsi kasus yang diselesaikan dan dikonfirmasi sesuai kebijakan.','resolved eligible cases / eligible cases closed * 100','percent','monthly','customer service case records'),
('TIBYAN_BOOKING_ACCURACY','TIBYAN','operations','Booking accuracy','Proporsi booking yang lolos verifikasi tanpa kesalahan material.','bookings without material error / bookings checked * 100','percent','per_departure','booking records and operations QC'),
('TIBYAN_DOCUMENT_ACCURACY','TIBYAN','operations','Travel document accuracy','Proporsi dokumen yang lengkap dan benar berdasarkan checklist resmi.','documents passing authorized checklist / documents checked * 100','percent','per_departure','document checklist and authorized verification'),
('MIZAN_RECONCILIATION_ACCURACY','MIZAN','finance','Reconciliation accuracy','Proporsi transaksi yang cocok dengan bukti/sumber keuangan resmi.','matched transactions / transactions reconciled * 100','percent','monthly','finance ledger and bank/payment evidence'),
('MIZAN_REPORT_ACCURACY','MIZAN','finance','Financial report accuracy','Proporsi sampel laporan yang sesuai dengan sumber transaksi tervalidasi.','validated report line items / report line items sampled * 100','percent','monthly','finance ledger and review records'),
('GENOSIS_DASHBOARD_ACCURACY','GENOSIS','intelligence','Dashboard data accuracy','Proporsi sampel metrik dashboard yang cocok dengan sumber otoritatif.','metrics matching source-of-truth / metrics sampled * 100','percent','monthly','dashboard lineage and source systems'),
('GENOSIS_REPORT_DELIVERY','GENOSIS','intelligence','Report delivery timeliness','Proporsi laporan yang disampaikan sesuai kalender pelaporan.','reports delivered by due date / reports due * 100','percent','monthly','report registry and delivery logs'),
('LOGOS_MARKETING_DELIVERY','LOGOS','marketing','Marketing delivery completion','Proporsi deliverable marketing yang selesai sesuai brief dan deadline.','accepted marketing deliverables on time / eligible deliverables * 100','percent','monthly','marketing task records and review decisions')
on conflict (code) do update set
  owner_agent_code = excluded.owner_agent_code,
  department = excluded.department,
  name = excluded.name,
  description = excluded.description,
  formula = excluded.formula,
  unit = excluded.unit,
  cadence = excluded.cadence,
  source_of_truth = excluded.source_of_truth,
  updated_at = now();

-- Intentionally do not populate target_value: numeric targets follow validated baselines.
