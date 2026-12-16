-- VENTOUR AI TEAM v1.0 — Phase 1 core schema
-- Apply in Supabase SQL editor or via Supabase CLI migration workflow.
create extension if not exists pgcrypto;

create table if not exists public.tenants (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  slug text not null unique,
  status text not null default 'active' check (status in ('active','suspended','closed')),
  created_at timestamptz not null default now()
);

create table if not exists public.tenant_members (
  tenant_id uuid not null references public.tenants(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  role text not null check (role in ('owner','admin','manager','operator','viewer')),
  created_at timestamptz not null default now(),
  primary key (tenant_id, user_id)
);

create table if not exists public.agents (
  id uuid primary key default gen_random_uuid(),
  code text not null unique,
  name text not null,
  role_title text not null,
  department text not null,
  reports_to_code text,
  agent_type text not null default 'specialist' check (agent_type in ('orchestrator','specialist')),
  status text not null default 'active' check (status in ('active','paused','retired')),
  capabilities jsonb not null default '[]'::jsonb,
  policy_profile text not null default 'standard',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.tasks (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null references public.tenants(id) on delete cascade,
  parent_task_id uuid references public.tasks(id) on delete set null,
  title text not null,
  description text not null,
  assigned_agent_id uuid references public.agents(id),
  created_by uuid references auth.users(id),
  status text not null default 'pending'
    check (status in ('pending','assigned','in_progress','review','revision','approval','completed','blocked','cancelled')),
  priority text not null default 'normal' check (priority in ('low','normal','high','urgent')),
  requires_human_approval boolean not null default true,
  due_at timestamptz,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index if not exists tasks_tenant_status_idx on public.tasks(tenant_id, status, created_at desc);
create index if not exists tasks_assigned_agent_idx on public.tasks(assigned_agent_id, status);

create table if not exists public.agent_runs (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null references public.tenants(id) on delete cascade,
  task_id uuid not null references public.tasks(id) on delete cascade,
  agent_id uuid not null references public.agents(id),
  run_number integer not null default 1,
  status text not null default 'queued'
    check (status in ('queued','running','succeeded','failed','cancelled')),
  input_summary text,
  output_summary text,
  model_provider text,
  model_name text,
  token_usage jsonb not null default '{}'::jsonb,
  error_code text,
  started_at timestamptz,
  finished_at timestamptz,
  created_at timestamptz not null default now(),
  unique(task_id, agent_id, run_number)
);

create table if not exists public.approvals (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null references public.tenants(id) on delete cascade,
  task_id uuid not null references public.tasks(id) on delete cascade,
  requested_action text not null,
  requested_by_agent_id uuid references public.agents(id),
  status text not null default 'pending' check (status in ('pending','approved','rejected','expired')),
  decided_by uuid references auth.users(id),
  decision_note text,
  decided_at timestamptz,
  created_at timestamptz not null default now()
);

create table if not exists public.audit_events (
  id bigint generated always as identity primary key,
  tenant_id uuid references public.tenants(id) on delete cascade,
  actor_user_id uuid references auth.users(id),
  actor_agent_id uuid references public.agents(id),
  event_type text not null,
  resource_type text not null,
  resource_id text,
  request_id text,
  details jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create index if not exists audit_events_tenant_created_idx on public.audit_events(tenant_id, created_at desc);

-- Tenant membership helper. SECURITY DEFINER avoids recursive RLS evaluation.
create or replace function public.is_tenant_member(target_tenant uuid)
returns boolean
language sql
stable
security definer
set search_path = public
as $$
  select exists (
    select 1 from public.tenant_members tm
    where tm.tenant_id = target_tenant and tm.user_id = auth.uid()
  );
$$;

revoke all on function public.is_tenant_member(uuid) from public;
grant execute on function public.is_tenant_member(uuid) to authenticated;

alter table public.tenants enable row level security;
alter table public.tenant_members enable row level security;
alter table public.agents enable row level security;
alter table public.tasks enable row level security;
alter table public.agent_runs enable row level security;
alter table public.approvals enable row level security;
alter table public.audit_events enable row level security;

create policy "members can read own tenants" on public.tenants
for select to authenticated using (public.is_tenant_member(id));

create policy "members can read tenant membership" on public.tenant_members
for select to authenticated using (public.is_tenant_member(tenant_id));

-- Agent catalog is global read-only to authenticated users in this initial edition.
create policy "authenticated can read agent catalog" on public.agents
for select to authenticated using (true);

create policy "members can read tenant tasks" on public.tasks
for select to authenticated using (public.is_tenant_member(tenant_id));
create policy "members can create tenant tasks" on public.tasks
for insert to authenticated with check (public.is_tenant_member(tenant_id));
create policy "members can update tenant tasks" on public.tasks
for update to authenticated using (public.is_tenant_member(tenant_id))
with check (public.is_tenant_member(tenant_id));

create policy "members can read tenant runs" on public.agent_runs
for select to authenticated using (public.is_tenant_member(tenant_id));
create policy "members can read tenant approvals" on public.approvals
for select to authenticated using (public.is_tenant_member(tenant_id));
create policy "members can read tenant audit" on public.audit_events
for select to authenticated using (public.is_tenant_member(tenant_id));

-- No client-side insert/update/delete policies for approvals, runs, audit_events or agents.
-- Backend service writes must use a restricted server-side role and validated tenant context.
