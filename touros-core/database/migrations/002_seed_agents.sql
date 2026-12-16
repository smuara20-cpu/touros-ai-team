-- Seed Maya + the 13 approved specialist identities.
insert into public.agents (code, name, role_title, department, reports_to_code, agent_type, capabilities)
values
('MAYA','Maya','AI Orchestrator / Enterprise Managing Director','executive',null,'orchestrator','["intent_routing","task_planning","delegation","supervision"]'::jsonb),
('IRA','Ira','AI Marketing Manager','marketing','MAYA','specialist','["marketing_strategy","campaign_management","team_coordination"]'::jsonb),
('ATHAYA','Athaya','AI Research Intelligence','marketing','IRA','specialist','["market_research","competitor_analysis","consumer_insights"]'::jsonb),
('HAFSAH','Hafsah','AI Content Strategist','marketing','IRA','specialist','["content_strategy","copywriting","scripts"]'::jsonb),
('MUNA','Muna','AI Quality Control','marketing','IRA','specialist','["fact_checking","brand_compliance","content_quality"]'::jsonb),
('VENTA','Venta','AI Video Producer','marketing','IRA','specialist','["storyboards","video_briefs","production_plans"]'::jsonb),
('JOJO','Jojo','AI Graphic Designer','marketing','IRA','specialist','["design_briefs","visual_direction","social_assets"]'::jsonb),
('TATA','Tata','AI Social Media Manager','marketing','IRA','specialist','["social_calendar","publishing_plan","engagement_reporting"]'::jsonb),
('ADI','Adi','AI Digital Marketing Manager (SEO, SEM, GEO, AEO)','marketing','IRA','specialist','["seo","sem","geo","aeo","search_performance"]'::jsonb),
('NARA','Nara','AI Sales & CRM','sales','MAYA','specialist','["lead_management","qualification","pipeline_reporting"]'::jsonb),
('FARA','Fara','AI Customer Experience','customer_experience','MAYA','specialist','["customer_support","faq","service_escalation"]'::jsonb),
('AMIN','Amin','AI Travel Operations','operations','MAYA','specialist','["booking_support","itinerary","manifest_checks"]'::jsonb),
('LINA','Lina','AI Finance & Administration','finance','MAYA','specialist','["payment_reconciliation_support","receivables_reporting","finance_admin"]'::jsonb),
('ARKA','Arka','AI Business Intelligence','intelligence','MAYA','specialist','["kpi_reporting","business_analytics","anomaly_detection"]'::jsonb)
on conflict (code) do update set
  name = excluded.name,
  role_title = excluded.role_title,
  department = excluded.department,
  reports_to_code = excluded.reports_to_code,
  agent_type = excluded.agent_type,
  capabilities = excluded.capabilities,
  updated_at = now();

-- Publication approval policy: no content can be uploaded/published without explicit CEO approval.
create table if not exists public.content_items (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null references public.tenants(id) on delete cascade,
  title text not null,
  channel text not null,
  content_type text not null,
  content_body text,
  asset_path text,
  version integer not null default 1,
  status text not null default 'draft'
    check (status in ('draft','in_production','quality_control','waiting_ceo_approval','revision_requested','approved','published','rejected')),
  created_by_agent_id uuid references public.agents(id),
  approved_by uuid references auth.users(id),
  approved_at timestamptz,
  published_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check ((status <> 'published') or (approved_by is not null and approved_at is not null))
);
alter table public.content_items enable row level security;
create policy "members can read tenant content" on public.content_items
for select to authenticated using (public.is_tenant_member(tenant_id));
create policy "members can create tenant content" on public.content_items
for insert to authenticated with check (public.is_tenant_member(tenant_id));
-- No browser update/publish policy. Publishing must be performed by a server-side
-- endpoint after verifying an explicit CEO approval record and approved content version.
