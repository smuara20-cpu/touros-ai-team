# TOUROS AI TEAM — Backend RBAC Enforcement (Migration 009)

This is a **review package** for the currently audited live database state (migrations 001–008A executed in Supabase) and the local repository whose migration directory currently contains only 001–004.

It is not an automatically applied migration. Back up the database, review the SQL, apply it manually in Supabase SQL Editor, then replace the listed backend files locally.

## Package contents

- `database/migrations/009_backend_rbac_enforcement.sql`
- `apps/api/app/auth.py`
- `apps/api/app/config.py`
- `apps/api/app/db.py`
- `apps/api/app/main.py`
- `apps/api/app/registry.py`
- `apps/api/app/schemas.py`
- `tests/test_static_contract.py`

## What this package changes

1. Requires an explicit `X-Tenant-ID` on tenant-scoped API operations. It never chooses an arbitrary tenant membership.
2. Verifies Supabase JWT issuer, audience, expiry, subject UUID and `role=authenticated`.
3. Runs each API database transaction under `SET LOCAL ROLE authenticated`, with transaction-local verified JWT claims so `auth.uid()` and RLS apply to the signed-in user.
4. Lists all 14 AI agents, including Sophia. Archon remains a human authority and is not included in the AI registry.
5. Requires the selected AI agent to have an active tenant assignment before task creation or permission checks.
6. Removes the client-controlled `requires_human_approval` field. API-created tasks always set it to `true`.
7. Adds an agent permission-check endpoint that calls `public.agent_has_permission`.
8. Adds a permission-change request workflow. Request creation does not change a permission. Only an active registered Archon can approve; the permission update is applied atomically by `decide_approval`.
9. Disables direct calls to `set_tenant_agent_permission` so they cannot bypass a fresh approval.
10. Replaces the approval trigger's custom-GUC check with a database execution-context check. The audited owner of `decide_approval` is `postgres`; its SECURITY DEFINER execution runs as `postgres`, while ordinary authenticated callers do not.
11. Removes direct task UPDATE and direct approval/audit writes from client roles.

## Important architecture boundary

The current repository does not contain an agent execution/run endpoint or worker invocation path. This package enforces the permission-check operation and provides the reusable database guard, but **it does not claim to secure an agent execution engine that is not present in the audited source**. Any future worker or tool-execution endpoint must call `agent_has_permission` for the exact agent, tenant and permission immediately before the action.

The API uses a private PostgreSQL `DATABASE_URL` to establish the connection, then switches to the `authenticated` role for each request transaction. Keep that credential server-side only. Do not expose it to a browser, mobile app, repository, or chat. The API must be the only component holding it. The role switch and JWT claim setup are not a substitute for protecting the API host and its database credential.

## Preconditions

- Live Supabase schema matches the column/function audits supplied for this project.
- Migration 008A has been applied and the audited function owners/search paths still match.
- `DATABASE_URL` is a private PostgreSQL connection URL whose login role can `SET LOCAL ROLE authenticated` (the Supabase `postgres` connection is expected here).
- `.env` exists at the repository root and contains real values, not `YOUR_PASSWORD` / `YOUR_PROJECT` placeholders.
- `SUPABASE_URL` and `SUPABASE_JWT_ISSUER` refer to the same Supabase project.
- The project has a valid backup before applying the migration.

## Apply sequence

1. **Backup first.** Take a Supabase backup or export the affected schema and data.
2. Review `009_backend_rbac_enforcement.sql` in full. It is written for the live schema confirmed in the user's audit, not for an empty database.
3. Run the migration manually in Supabase SQL Editor. Do not run it twice blindly; inspect migration state and resulting objects first if execution reports an error.
4. Run the post-migration verification queries below.
5. Copy the six Python files from `apps/api/app/` into the same paths in the local project. Keep a copy of the original files.
6. Run the static tests and Python compilation.
7. Configure the real `.env` locally. Never commit it.
8. Start the API from the repository root with `uvicorn app.main:app --app-dir apps/api --reload`.
9. Run the acceptance tests below with Archon and a non-Archon authenticated account before any production deployment.

## Post-migration SQL verification

```sql
-- 1. Confirm protected functions and search paths.
SELECT p.proname, r.rolname AS owner, p.prosecdef, p.proconfig
FROM pg_proc p
JOIN pg_namespace n ON n.oid = p.pronamespace
JOIN pg_roles r ON r.oid = p.proowner
WHERE n.nspname = 'public'
  AND p.proname IN (
    'decide_approval', 'guard_approval_decision',
    'request_agent_permission_change', 'record_api_audit_event',
    'set_tenant_agent_permission'
  )
ORDER BY p.proname;

-- 2. Confirm task UPDATE policy is gone.
SELECT policyname, cmd
FROM pg_policies
WHERE schemaname = 'public' AND tablename = 'tasks';

-- 3. Confirm approval/audit direct privileges are absent for authenticated.
SELECT table_name, privilege_type
FROM information_schema.role_table_grants
WHERE table_schema = 'public'
  AND grantee = 'authenticated'
  AND table_name IN ('approvals', 'audit_events', 'agent_permission_change_requests')
ORDER BY table_name, privilege_type;

-- 4. Confirm baseline is unchanged: 14 assignments and 45 enabled permissions.
SELECT
  (SELECT count(*) FROM public.tenant_agent_assignments
   WHERE tenant_id = 'd1aa4320-80ab-45b0-9db4-669eeb962aa9'
     AND assignment_status = 'active') AS active_assignments,
  (SELECT count(*) FROM public.tenant_agent_permissions
   WHERE tenant_id = 'd1aa4320-80ab-45b0-9db4-669eeb962aa9'
     AND is_enabled = true) AS enabled_permissions;
```

Expected baseline values: `active_assignments = 14`, `enabled_permissions = 45`. Migration 009 does not update these rows.

## API request examples

Every tenant-scoped route requires both:

- `Authorization: Bearer <Supabase access token>`
- `X-Tenant-ID: d1aa4320-80ab-45b0-9db4-669eeb962aa9`

Permission check:

```http
POST /api/v1/agents/LOGOS/permission-check
Content-Type: application/json

{"permission_code":"marketing.campaign_analyze"}
```

Create a permission-change request (does not apply the change):

```http
POST /api/v1/permission-change-requests
Content-Type: application/json

{
  "agent_code": "LOGOS",
  "permission_code": "marketing.campaign_analyze",
  "enabled": false,
  "reason": "Requesting a temporary removal pending security review."
}
```

Archon decision:

```http
POST /api/v1/approvals/<approval-uuid>/decision
Content-Type: application/json

{"decision":"approved","decision_note":"Reviewed and approved by Archon."}
```

The database verifies that the caller is the active Archon for the approval's tenant. A non-Archon caller must be rejected even if they change `X-Tenant-ID`.

## Local validation

From the repository root:

```powershell
python -m compileall apps\api\app
python -m unittest discover -s tests -p "test_static_contract.py" -v
```

The tests are static contract checks only. They do not prove that a live Supabase database, JWT, RLS policy or API request is working.

## Required live acceptance tests before production

1. A member of tenant A cannot read or write tenant B data by changing `X-Tenant-ID`.
2. A user with no membership for the supplied tenant is rejected.
3. An agent with no active assignment is rejected before task assignment or permission check.
4. `agent_has_permission` returns true only for an enabled, active, non-`archon_only` permission and active assignment.
5. A permission-change request leaves the 45-permission baseline unchanged while pending.
6. A non-Archon cannot approve or reject an approval.
7. Archon can decide only approvals belonging to a tenant where Archon is still an active member and registered authority.
8. Approval rejection leaves permission rows unchanged.
9. Approval acceptance applies exactly the requested single permission change and writes audit events.
10. Direct `UPDATE` of approvals/tasks and direct permission mutation function calls fail for authenticated clients.
11. Attempting to set `touros.approval_decision=authorized` manually does not authorize approval changes.
12. Concurrent decisions on one approval result in exactly one final decision.

## Not production-ready until

- The migration has been applied and all post-migration SQL checks pass.
- API JWT validation has been tested using real Supabase access tokens.
- The API's PostgreSQL role switch and RLS behavior have been verified against the live project.
- The acceptance tests above pass.
- The future agent worker/tool execution path uses the RBAC guard before every action.
- Secrets are stored in a secure deployment secret manager and not in source control.
