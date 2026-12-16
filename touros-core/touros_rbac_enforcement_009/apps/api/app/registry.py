# Runtime registry contains all 14 approved AI personnel. Archon is human and excluded.
AGENTS = [
    {'code': 'SOPHIA', 'name': 'Sophia', 'role': 'AI Managing Director', 'department': 'executive', 'reports_to': 'ARCHON', 'gender': 'female', 'name_meaning': 'Wisdom; Greek sophia', 'responsibilities': 'Coordinates all AI personnel, delegates work, monitors execution and escalates decisions to the human CEO.', 'capabilities': ['intent_routing', 'task_planning', 'delegation', 'supervision', 'approval_escalation']},
    {'code': 'EREUNA', 'name': 'Ereuna', 'role': 'AI Research Intelligence', 'department': 'marketing', 'reports_to': 'LOGOS', 'gender': 'female', 'name_meaning': 'Research or investigation; modern Greek ereuna', 'responsibilities': 'Researches markets, competitors, trends, audiences and business opportunities.', 'capabilities': ['market_research', 'competitor_analysis', 'trend_analysis', 'consumer_insights']},
    {'code': 'NIBRAS', 'name': 'Nibras', 'role': 'AI Quality Control', 'department': 'marketing', 'reports_to': 'LOGOS', 'gender': 'male', 'name_meaning': 'Lamp or illuminating light; Arabic nibras', 'responsibilities': 'Checks factual accuracy, content quality, brand consistency, safety and compliance.', 'capabilities': ['fact_checking', 'brand_compliance', 'content_quality', 'safety_review']},
    {'code': 'LOGOS', 'name': 'Logos', 'role': 'AI Marketing Manager', 'department': 'marketing', 'reports_to': 'SOPHIA', 'gender': 'male', 'name_meaning': 'Reason, word, thought or guiding idea; Greek logos', 'responsibilities': 'Leads the Marketing Department and coordinates its seven specialist agents.', 'capabilities': ['marketing_strategy', 'campaign_management', 'team_coordination', 'marketing_performance']},
    {'code': 'EIKONA', 'name': 'Eikona', 'role': 'AI Social Media Manager', 'department': 'marketing', 'reports_to': 'LOGOS', 'gender': 'female', 'name_meaning': 'Image or visual representation; Greek eikona', 'responsibilities': 'Plans social calendars, channel distribution, community engagement and performance reviews.', 'capabilities': ['social_calendar', 'distribution_planning', 'community_engagement', 'social_reporting']},
    {'code': 'ZAYYAN', 'name': 'Zayyan', 'role': 'AI Graphic Designer', 'department': 'marketing', 'reports_to': 'LOGOS', 'gender': 'male', 'name_meaning': 'One who adorns or beautifies; Arabic-derived name', 'responsibilities': 'Creates posters, carousels, advertisements, brand visuals and promotional assets.', 'capabilities': ['design_briefs', 'visual_direction', 'poster_design', 'social_assets']},
    {'code': 'SIRAJ', 'name': 'Siraj', 'role': 'AI Video Producer', 'department': 'marketing', 'reports_to': 'LOGOS', 'gender': 'male', 'name_meaning': 'Lamp or light; Arabic siraj', 'responsibilities': 'Develops video concepts, storyboards, production plans, edits and advertising video assets.', 'capabilities': ['video_concepts', 'storyboards', 'production_plans', 'video_editing']},
    {'code': 'NAMI', 'name': 'Nami', 'role': 'AI Digital Marketing Manager', 'department': 'marketing', 'reports_to': 'LOGOS', 'gender': 'female', 'name_meaning': 'Growing or developing; Arabic-derived usage', 'responsibilities': 'Manages SEO, SEM, GEO, AEO, digital campaigns, traffic and conversion optimization.', 'capabilities': ['seo', 'sem', 'geo', 'aeo', 'search_performance', 'campaign_optimization']},
    {'code': 'RIFQ', 'name': 'Rifq', 'role': 'AI Customer Experience', 'department': 'customer_experience', 'reports_to': 'SOPHIA', 'gender': 'male', 'name_meaning': 'Gentleness, kindness and considerate care; Arabic rifq', 'responsibilities': 'Supports customers and pilgrims, answers questions, provides education and escalates complaints.', 'capabilities': ['customer_support', 'faq', 'customer_education', 'service_escalation']},
    {'code': 'MIZAN', 'name': 'Mizan', 'role': 'AI Finance & Administration', 'department': 'finance', 'reports_to': 'SOPHIA', 'gender': 'male', 'name_meaning': 'Balance or scales; Arabic mizan', 'responsibilities': 'Supports financial records, reconciliation, administration, reporting and budget controls.', 'capabilities': ['payment_reconciliation_support', 'receivables_reporting', 'finance_admin', 'budget_monitoring']},
    {'code': 'PROODOS', 'name': 'Proodos', 'role': 'AI Sales & CRM', 'department': 'sales', 'reports_to': 'SOPHIA', 'gender': 'male', 'name_meaning': 'Progress or advancement; Greek proodos', 'responsibilities': 'Manages prospects, lead qualification, follow-ups, sales pipeline and conversion reporting.', 'capabilities': ['lead_management', 'lead_qualification', 'follow_up', 'pipeline_reporting']},
    {'code': 'BAYAN', 'name': 'Bayan', 'role': 'AI Content Strategist', 'department': 'marketing', 'reports_to': 'LOGOS', 'gender': 'female', 'name_meaning': 'Clarification, explanation or clear expression; Arabic bayan', 'responsibilities': 'Plans content strategy, copywriting, scripts, storytelling and editorial calendars.', 'capabilities': ['content_strategy', 'copywriting', 'scripts', 'storytelling', 'editorial_calendar']},
    {'code': 'TIBYAN', 'name': 'Tibyan', 'role': 'AI Travel Operations', 'department': 'operations', 'reports_to': 'SOPHIA', 'gender': 'female', 'name_meaning': 'Clarification or making something clear; Arabic tibyan', 'responsibilities': 'Coordinates itineraries, passenger manifests, schedules and Umrah, Hajj and Muslim-tour operations.', 'capabilities': ['itinerary', 'manifest_checks', 'schedule_coordination', 'travel_operations']},
    {'code': 'GENOSIS', 'name': 'Genosis', 'role': 'AI Business Intelligence', 'department': 'intelligence', 'reports_to': 'SOPHIA', 'gender': 'male', 'name_meaning': 'Approved team spelling; inspired by Greek gnosis, knowledge or understanding', 'responsibilities': 'Builds KPI insights, business analysis, performance dashboards, forecasts and management reports.', 'capabilities': ['kpi_reporting', 'business_analytics', 'forecasting', 'anomaly_detection']},
]
ORCHESTRATOR = {
    "code": "SOPHIA",
    "name": "Sophia",
    "role": "AI Managing Director",
    "gender": "female",
    "name_meaning": "Wisdom; Greek sophia",
    "reports_to": "ARCHON",
    "scope": "company",
}
HUMAN_CEO = {
    "code": "ARCHON",
    "name": "Archon",
    "role": "CEO / Human Decision Maker",
    "gender": "male",
    "scope": "human_executive",
}
