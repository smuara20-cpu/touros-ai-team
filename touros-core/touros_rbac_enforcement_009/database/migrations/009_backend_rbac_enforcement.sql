-- TOUROS AI TEAM — Migration 009
-- Backend RBAC enforcement, approval hardening, and permission-change approval workflow.
-- Apply only after taking a database backup and reviewing this migration against the live schema.

BEGIN;

-- -----------------------------------------------------------------------------
-- 1. Remove direct task UPDATE capability from tenant members.
--    Task lifecycle changes must be performed by a future guarded backend path.
-- -----------------------------------------------------------------------------
DROP POLICY IF EXISTS "members can update tenant tasks" ON public.tasks;
REVOKE UPDATE, DELETE ON TABLE public.tasks FROM PUBLIC, anon, authenticated, service_role;
GRANT SELECT, INSERT ON TABLE public.tasks TO authenticated;

-- -----------------------------------------------------------------------------
-- 2. Approval records are readable, but decisions are function-only.
-- -----------------------------------------------------------------------------
REVOKE INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER
ON TABLE public.approvals FROM PUBLIC, anon, authenticated, service_role;
GRANT SELECT ON TABLE public.approvals TO authenticated;

-- -----------------------------------------------------------------------------
-- 3. Audit events are append-only through a validated SECURITY DEFINER function.
-- -----------------------------------------------------------------------------
REVOKE INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER
ON TABLE public.audit_events FROM PUBLIC, anon, authenticated, service_role;
GRANT SELECT ON TABLE public.audit_events TO authenticated;

CREATE OR REPLACE FUNCTION public.record_api_audit_event(
    p_tenant_id uuid,
    p_event_type text,
    p_resource_type text,
    p_resource_id text DEFAULT NULL,
    p_request_id text DEFAULT NULL,
    p_details jsonb DEFAULT '{}'::jsonb
)
RETURNS bigint
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $function$
DECLARE
    v_user_id uuid;
    v_event_id bigint;
BEGIN
    v_user_id := auth.uid();
    IF v_user_id IS NULL THEN
        RAISE EXCEPTION 'Authentication required';
    END IF;
    IF NOT public.is_tenant_member(p_tenant_id) THEN
        RAISE EXCEPTION 'Tenant membership required';
    END IF;
    IF p_event_type IS NULL OR length(trim(p_event_type)) = 0
       OR p_resource_type IS NULL OR length(trim(p_resource_type)) = 0 THEN
        RAISE EXCEPTION 'Audit event and resource type are required';
    END IF;

    INSERT INTO public.audit_events (
        tenant_id, actor_user_id, actor_agent_id,
        event_type, resource_type, resource_id,
        request_id, details
    ) VALUES (
        p_tenant_id, v_user_id, NULL,
        p_event_type, p_resource_type, p_resource_id,
        p_request_id, COALESCE(p_details, '{}'::jsonb)
    ) RETURNING id INTO v_event_id;

    RETURN v_event_id;
END;
$function$;

REVOKE ALL ON FUNCTION public.record_api_audit_event(uuid,text,text,text,text,jsonb) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.record_api_audit_event(uuid,text,text,text,text,jsonb) TO authenticated;

-- -----------------------------------------------------------------------------
-- 4. Permission-change requests. No direct table write privileges are granted.
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.agent_permission_change_requests (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id uuid NOT NULL REFERENCES public.tenants(id) ON DELETE CASCADE,
    task_id uuid NOT NULL REFERENCES public.tasks(id) ON DELETE RESTRICT,
    approval_id uuid UNIQUE REFERENCES public.approvals(id) ON DELETE RESTRICT,
    agent_id uuid NOT NULL REFERENCES public.agents(id),
    permission_code text NOT NULL REFERENCES public.agent_permission_catalog(permission_code),
    requested_enabled boolean NOT NULL,
    requested_by_user_id uuid NOT NULL REFERENCES auth.users(id),
    reason text NOT NULL,
    status text NOT NULL DEFAULT 'pending'
        CHECK (status IN ('pending','applied','rejected')),
    created_at timestamptz NOT NULL DEFAULT now(),
    decided_at timestamptz
);

CREATE INDEX IF NOT EXISTS agent_permission_change_requests_tenant_status_idx
ON public.agent_permission_change_requests(tenant_id, status, created_at DESC);

ALTER TABLE public.agent_permission_change_requests ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.agent_permission_change_requests FORCE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS "tenant members can read permission change requests"
ON public.agent_permission_change_requests;
CREATE POLICY "tenant members can read permission change requests"
ON public.agent_permission_change_requests
FOR SELECT TO authenticated
USING (public.is_tenant_member(tenant_id));

REVOKE ALL ON TABLE public.agent_permission_change_requests
FROM PUBLIC, anon, authenticated, service_role;
GRANT SELECT ON TABLE public.agent_permission_change_requests TO authenticated;

-- -----------------------------------------------------------------------------
-- 5. Approval trigger no longer trusts a user-settable custom GUC.
--    The verified owner of decide_approval() is postgres. A direct UPDATE made
--    under authenticated/service_role cannot satisfy current_user = postgres.
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.guard_approval_decision()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = public, pg_temp
AS $function$
BEGIN
    IF TG_OP = 'DELETE' THEN
        RAISE EXCEPTION 'Approval records cannot be deleted';
    END IF;

    IF OLD.status <> 'pending' THEN
        RAISE EXCEPTION 'Finalized approval decisions cannot be modified';
    END IF;

    IF current_user <> 'postgres' THEN
        RAISE EXCEPTION 'Approval changes must use the privileged decision function';
    END IF;

    IF NEW.id IS DISTINCT FROM OLD.id
       OR NEW.tenant_id IS DISTINCT FROM OLD.tenant_id
       OR NEW.task_id IS DISTINCT FROM OLD.task_id
       OR NEW.requested_action IS DISTINCT FROM OLD.requested_action
       OR NEW.requested_by_agent_id IS DISTINCT FROM OLD.requested_by_agent_id
       OR NEW.created_at IS DISTINCT FROM OLD.created_at THEN
        RAISE EXCEPTION 'Approval request identity and content are immutable';
    END IF;

    IF NEW.status NOT IN ('approved', 'rejected')
       OR NEW.decided_by IS NULL
       OR NEW.decided_by IS DISTINCT FROM auth.uid()
       OR NEW.decided_at IS NULL THEN
        RAISE EXCEPTION 'Invalid approval decision';
    END IF;

    RETURN NEW;
END;
$function$;

-- -----------------------------------------------------------------------------
-- 6. Direct permission mutation function is disabled. Future changes must be
--    requested and then applied atomically by decide_approval().
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.set_tenant_agent_permission(
    p_tenant_id uuid,
    p_agent_id uuid,
    p_permission_code text,
    p_enabled boolean
)
RETURNS void
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $function$
BEGIN
    RAISE EXCEPTION
      'Direct permission changes are disabled. Submit a permission-change request and obtain a fresh Archon approval.';
END;
$function$;

REVOKE ALL ON FUNCTION public.set_tenant_agent_permission(uuid,uuid,text,boolean) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.set_tenant_agent_permission(uuid,uuid,text,boolean) TO authenticated;

-- -----------------------------------------------------------------------------
-- 7. Request a permission change. Request creation does not change RBAC state.
--    Any tenant member may request; only the registered active Archon may decide.
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.request_agent_permission_change(
    p_tenant_id uuid,
    p_agent_id uuid,
    p_permission_code text,
    p_enabled boolean,
    p_reason text
)
RETURNS uuid
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $function$
DECLARE
    v_user_id uuid;
    v_assignment_status text;
    v_archon_only boolean;
    v_permission_active boolean;
    v_task_id uuid;
    v_approval_id uuid;
    v_request_id uuid;
BEGIN
    v_user_id := auth.uid();
    IF v_user_id IS NULL THEN
        RAISE EXCEPTION 'Authentication required';
    END IF;
    IF NOT public.is_tenant_member(p_tenant_id) THEN
        RAISE EXCEPTION 'Tenant membership required';
    END IF;
    IF p_reason IS NULL OR length(trim(p_reason)) < 8 THEN
        RAISE EXCEPTION 'A meaningful reason of at least 8 characters is required';
    END IF;

    SELECT assignment_status INTO v_assignment_status
    FROM public.tenant_agent_assignments
    WHERE tenant_id = p_tenant_id AND agent_id = p_agent_id;
    IF NOT FOUND OR v_assignment_status <> 'active' THEN
        RAISE EXCEPTION 'Target agent must have an active tenant assignment';
    END IF;

    SELECT archon_only, is_active
    INTO v_archon_only, v_permission_active
    FROM public.agent_permission_catalog
    WHERE permission_code = p_permission_code;
    IF NOT FOUND OR NOT v_permission_active THEN
        RAISE EXCEPTION 'Permission is unavailable';
    END IF;
    IF v_archon_only THEN
        RAISE EXCEPTION 'ARCHON-only permissions cannot be assigned to AI agents';
    END IF;

    IF EXISTS (
        SELECT 1 FROM public.agent_permission_change_requests r
        WHERE r.tenant_id = p_tenant_id
          AND r.agent_id = p_agent_id
          AND r.permission_code = p_permission_code
          AND r.status = 'pending'
    ) THEN
        RAISE EXCEPTION 'A pending request already exists for this agent permission';
    END IF;

    INSERT INTO public.tasks (
        tenant_id, title, description, assigned_agent_id,
        created_by, status, priority, requires_human_approval, metadata
    ) VALUES (
        p_tenant_id,
        'Archon approval: permission change for agent',
        'Requested permission change: ' || p_permission_code ||
          ' => ' || CASE WHEN p_enabled THEN 'enabled' ELSE 'disabled' END ||
          '. Reason: ' || trim(p_reason),
        p_agent_id,
        v_user_id,
        'pending',
        'high',
        true,
        jsonb_build_object(
            'request_type', 'agent.permission.change',
            'agent_id', p_agent_id,
            'permission_code', p_permission_code,
            'requested_enabled', p_enabled
        )
    ) RETURNING id INTO v_task_id;

    INSERT INTO public.approvals (
        tenant_id, task_id, requested_action, requested_by_agent_id
    ) VALUES (
        p_tenant_id, v_task_id, 'agent.permission.change', p_agent_id
    ) RETURNING id INTO v_approval_id;

    INSERT INTO public.agent_permission_change_requests (
        tenant_id, task_id, approval_id, agent_id, permission_code,
        requested_enabled, requested_by_user_id, reason
    ) VALUES (
        p_tenant_id, v_task_id, v_approval_id, p_agent_id, p_permission_code,
        p_enabled, v_user_id, trim(p_reason)
    ) RETURNING id INTO v_request_id;

    INSERT INTO public.audit_events (
        tenant_id, actor_user_id, event_type, resource_type, resource_id, details
    ) VALUES (
        p_tenant_id, v_user_id, 'agent.permission.change.requested',
        'agent_permission_change_request', v_request_id::text,
        jsonb_build_object(
            'agent_id', p_agent_id,
            'permission_code', p_permission_code,
            'requested_enabled', p_enabled,
            'approval_id', v_approval_id,
            'task_id', v_task_id
        )
    );

    RETURN v_approval_id;
END;
$function$;

REVOKE ALL ON FUNCTION public.request_agent_permission_change(uuid,uuid,text,boolean,text)
FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.request_agent_permission_change(uuid,uuid,text,boolean,text)
TO authenticated;

-- -----------------------------------------------------------------------------
-- 8. Replace decision function: require active Archon + tenant membership,
--    lock pending approval, apply permission change only after approval.
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.decide_approval(
    p_approval_id uuid,
    p_decision text,
    p_decision_note text DEFAULT NULL
)
RETURNS public.approvals
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $function$
DECLARE
    v_user_id uuid;
    v_approval public.approvals%ROWTYPE;
    v_change public.agent_permission_change_requests%ROWTYPE;
BEGIN
    v_user_id := auth.uid();
    IF v_user_id IS NULL THEN
        RAISE EXCEPTION 'Authenticated human identity is required';
    END IF;
    IF p_decision NOT IN ('approved', 'rejected') THEN
        RAISE EXCEPTION 'Decision must be approved or rejected';
    END IF;

    SELECT * INTO v_approval
    FROM public.approvals
    WHERE id = p_approval_id
    FOR UPDATE;
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Approval does not exist';
    END IF;

    IF NOT public.is_tenant_member(v_approval.tenant_id)
       OR NOT public.is_active_archon(v_approval.tenant_id) THEN
        RAISE EXCEPTION 'Only the registered active Archon who belongs to this tenant can decide';
    END IF;
    IF v_approval.status <> 'pending' THEN
        RAISE EXCEPTION 'Approval has already been decided';
    END IF;

    UPDATE public.approvals
    SET status = p_decision,
        decided_by = v_user_id,
        decision_note = p_decision_note,
        decided_at = now()
    WHERE id = p_approval_id
    RETURNING * INTO v_approval;

    IF v_approval.requested_action = 'agent.permission.change' THEN
        SELECT * INTO v_change
        FROM public.agent_permission_change_requests
        WHERE approval_id = p_approval_id
        FOR UPDATE;
        IF NOT FOUND OR v_change.status <> 'pending' THEN
            RAISE EXCEPTION 'Permission-change request is missing or already finalized';
        END IF;

        IF p_decision = 'approved' THEN
            IF NOT EXISTS (
                SELECT 1 FROM public.tenant_agent_assignments a
                WHERE a.tenant_id = v_change.tenant_id
                  AND a.agent_id = v_change.agent_id
                  AND a.assignment_status = 'active'
            ) THEN
                RAISE EXCEPTION 'Target agent assignment is no longer active';
            END IF;
            IF NOT EXISTS (
                SELECT 1 FROM public.agent_permission_catalog c
                WHERE c.permission_code = v_change.permission_code
                  AND c.is_active = true
                  AND c.archon_only = false
            ) THEN
                RAISE EXCEPTION 'Requested permission is no longer available';
            END IF;

            INSERT INTO public.tenant_agent_permissions (
                tenant_id, agent_id, permission_code, is_enabled,
                granted_by, created_at, updated_at
            ) VALUES (
                v_change.tenant_id, v_change.agent_id, v_change.permission_code,
                v_change.requested_enabled, v_user_id, now(), now()
            )
            ON CONFLICT (tenant_id, agent_id, permission_code)
            DO UPDATE SET
                is_enabled = EXCLUDED.is_enabled,
                granted_by = EXCLUDED.granted_by,
                updated_at = now();

            UPDATE public.agent_permission_change_requests
            SET status = 'applied', decided_at = now()
            WHERE id = v_change.id;

            INSERT INTO public.audit_events (
                tenant_id, actor_user_id, event_type, resource_type, resource_id, details
            ) VALUES (
                v_change.tenant_id, v_user_id, 'agent.permission.changed',
                'tenant_agent_permissions', v_change.agent_id::text,
                jsonb_build_object(
                    'agent_id', v_change.agent_id,
                    'permission_code', v_change.permission_code,
                    'enabled', v_change.requested_enabled,
                    'approval_id', p_approval_id,
                    'approved_by', v_user_id
                )
            );
        ELSE
            UPDATE public.agent_permission_change_requests
            SET status = 'rejected', decided_at = now()
            WHERE id = v_change.id;
        END IF;
    END IF;

    INSERT INTO public.audit_events (
        tenant_id, actor_user_id, actor_agent_id, event_type,
        resource_type, resource_id, details
    ) VALUES (
        v_approval.tenant_id, v_user_id, NULL,
        'approval.' || p_decision, 'approval', v_approval.id::text,
        jsonb_build_object(
            'task_id', v_approval.task_id,
            'requested_action', v_approval.requested_action,
            'decision', p_decision,
            'decision_note', p_decision_note,
            'decided_by', v_user_id,
            'decided_at', v_approval.decided_at
        )
    );

    RETURN v_approval;
END;
$function$;

REVOKE ALL ON FUNCTION public.decide_approval(uuid,text,text) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.decide_approval(uuid,text,text) TO authenticated;

-- -----------------------------------------------------------------------------
-- 9. Keep tenant membership and assignment/permission reads available to API.
-- -----------------------------------------------------------------------------
GRANT SELECT ON TABLE public.agents,
    public.tenant_agent_assignments,
    public.tenant_agent_permissions,
    public.agent_permission_catalog,
    public.tenant_members
TO authenticated;

REVOKE ALL ON TABLE public.tenant_authorities FROM PUBLIC, anon, authenticated, service_role;

COMMIT;

-- Post-migration smoke checks (run separately after migration):
-- SELECT proname, prosecdef, proconfig FROM pg_proc
-- WHERE proname IN ('decide_approval','request_agent_permission_change','record_api_audit_event');
-- SELECT policyname, cmd FROM pg_policies
-- WHERE schemaname='public' AND tablename IN ('tasks','approvals','audit_events','agent_permission_change_requests');
