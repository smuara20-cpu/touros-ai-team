-- TOUROS AI TEAM approved roster v2. Adds role metadata and supersedes the legacy VENTOUR roster.
alter table public.agents add column if not exists gender text;
alter table public.agents add column if not exists name_meaning text;
alter table public.agents add column if not exists responsibilities text;

-- Retire legacy identities from the previous starter roster.
update public.agents set status='retired', updated_at=now()
where code in ('MAYA','IRA','ATHAYA','HAFSAH','MUNA','VENTA','JOJO','TATA','ADI','NARA','FARA','AMIN','LINA','ARKA');

-- Archon is the human CEO and intentionally is not stored as an AI agent.
insert into public.agents (code,name,role_title,department,reports_to_code,agent_type,capabilities,gender,name_meaning,responsibilities) values
('SOPHIA','Sophia','AI Managing Director','executive','ARCHON','orchestrator','["intent_routing", "task_planning", "delegation", "supervision", "approval_escalation"]'::jsonb,'female','Wisdom; Greek sophia','Coordinates all AI personnel, delegates work, monitors execution and escalates decisions to the human CEO.'),
('LOGOS','Logos','AI Marketing Manager','marketing','SOPHIA','specialist','["marketing_strategy", "campaign_management", "team_coordination", "marketing_performance"]'::jsonb,'male','Reason, word, thought or guiding idea; Greek logos','Leads the Marketing Department and coordinates its seven specialist agents.'),
('EREUNA','Ereuna','AI Research Intelligence','marketing','LOGOS','specialist','["market_research", "competitor_analysis", "trend_analysis", "consumer_insights"]'::jsonb,'female','Research or investigation; modern Greek ereuna','Researches markets, competitors, trends, audiences and business opportunities.'),
('NIBRAS','Nibras','AI Quality Control','marketing','LOGOS','specialist','["fact_checking", "brand_compliance", "content_quality", "safety_review"]'::jsonb,'male','Lamp or illuminating light; Arabic nibras','Checks factual accuracy, content quality, brand consistency, safety and compliance.'),
('EIKONA','Eikona','AI Social Media Manager','marketing','LOGOS','specialist','["social_calendar", "distribution_planning", "community_engagement", "social_reporting"]'::jsonb,'female','Image or visual representation; Greek eikona','Plans social calendars, channel distribution, community engagement and performance reviews.'),
('ZAYYAN','Zayyan','AI Graphic Designer','marketing','LOGOS','specialist','["design_briefs", "visual_direction", "poster_design", "social_assets"]'::jsonb,'male','One who adorns or beautifies; Arabic-derived name','Creates posters, carousels, advertisements, brand visuals and promotional assets.'),
('SIRAJ','Siraj','AI Video Producer','marketing','LOGOS','specialist','["video_concepts", "storyboards", "production_plans", "video_editing"]'::jsonb,'male','Lamp or light; Arabic siraj','Develops video concepts, storyboards, production plans, edits and advertising video assets.'),
('NAMI','Nami','AI Digital Marketing Manager','marketing','LOGOS','specialist','["seo", "sem", "geo", "aeo", "search_performance", "campaign_optimization"]'::jsonb,'female','Growing or developing; Arabic-derived usage','Manages SEO, SEM, GEO, AEO, digital campaigns, traffic and conversion optimization.'),
('BAYAN','Bayan','AI Content Strategist','marketing','LOGOS','specialist','["content_strategy", "copywriting", "scripts", "storytelling", "editorial_calendar"]'::jsonb,'female','Clarification, explanation or clear expression; Arabic bayan','Plans content strategy, copywriting, scripts, storytelling and editorial calendars.'),
('PROODOS','Proodos','AI Sales & CRM','sales','SOPHIA','specialist','["lead_management", "lead_qualification", "follow_up", "pipeline_reporting"]'::jsonb,'male','Progress or advancement; Greek proodos','Manages prospects, lead qualification, follow-ups, sales pipeline and conversion reporting.'),
('RIFQ','Rifq','AI Customer Experience','customer_experience','SOPHIA','specialist','["customer_support", "faq", "customer_education", "service_escalation"]'::jsonb,'male','Gentleness, kindness and considerate care; Arabic rifq','Supports customers and pilgrims, answers questions, provides education and escalates complaints.'),
('TIBYAN','Tibyan','AI Travel Operations','operations','SOPHIA','specialist','["itinerary", "manifest_checks", "schedule_coordination", "travel_operations"]'::jsonb,'female','Clarification or making something clear; Arabic tibyan','Coordinates itineraries, passenger manifests, schedules and Umrah, Hajj and Muslim-tour operations.'),
('MIZAN','Mizan','AI Finance & Administration','finance','SOPHIA','specialist','["payment_reconciliation_support", "receivables_reporting", "finance_admin", "budget_monitoring"]'::jsonb,'male','Balance or scales; Arabic mizan','Supports financial records, reconciliation, administration, reporting and budget controls.'),
('GENOSIS','Genosis','AI Business Intelligence','intelligence','SOPHIA','specialist','["kpi_reporting", "business_analytics", "forecasting", "anomaly_detection"]'::jsonb,'male','Approved team spelling; inspired by Greek gnosis, knowledge or understanding','Builds KPI insights, business analysis, performance dashboards, forecasts and management reports.')
on conflict (code) do update set
  name=excluded.name, role_title=excluded.role_title, department=excluded.department,
  reports_to_code=excluded.reports_to_code, agent_type=excluded.agent_type,
  capabilities=excluded.capabilities, gender=excluded.gender,
  name_meaning=excluded.name_meaning, responsibilities=excluded.responsibilities,
  status='active', updated_at=now();
