from contextlib import asynccontextmanager
from uuid import UUID

from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from psycopg.types.json import Jsonb

from .config import settings
from .registry import AGENTS, ORCHESTRATOR, HUMAN_CEO
from .schemas import (
    TaskCreate,
    PermissionCheck,
    PermissionChangeRequest,
    ApprovalDecision,
)
from .auth import current_user
from .db import connection


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title=settings.app_name,
    version="1.1.0",
    description=(
        "TOUROS AI TEAM API — authenticated tenant context, database-backed "
        "agent RBAC, and Archon approval workflow."
    ),
    lifespan=lifespan,
)

origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type", "X-Request-ID", "X-Tenant-ID"],
)

AGENT_BY_CODE = {agent["code"]: agent for agent in AGENTS}


def parse_tenant_id(value: str | None) -> UUID:
    if not value:
        raise HTTPException(
            status_code=400,
            detail="X-Tenant-ID header is required; tenant selection must be explicit",
        )
    try:
        return UUID(value)
    except (TypeError, ValueError):
        raise HTTPException(status_code=400, detail="X-Tenant-ID must be a UUID")


def require_tenant_member(conn, tenant_id: UUID) -> None:
    row = conn.execute(
        "SELECT public.is_tenant_member(%s) AS is_member",
        (tenant_id,),
    ).fetchone()
    if not row or not row["is_member"]:
        raise HTTPException(status_code=403, detail="User is not a member of this tenant")


def resolve_agent(conn, agent_code: str) -> dict:
    row = conn.execute(
        """SELECT id, code, name, status, agent_type
           FROM public.agents
           WHERE code = %s""",
        (agent_code.upper(),),
    ).fetchone()
    if not row or row["status"] != "active":
        raise HTTPException(status_code=404, detail="Active AI agent not found")
    return row


def require_active_assignment(conn, tenant_id: UUID, agent_id: UUID) -> None:
    row = conn.execute(
        """SELECT assignment_status
           FROM public.tenant_agent_assignments
           WHERE tenant_id = %s AND agent_id = %s""",
        (tenant_id, agent_id),
    ).fetchone()
    if not row or row["assignment_status"] != "active":
        raise HTTPException(status_code=403, detail="AI agent is not actively assigned to this tenant")


@app.get("/health", tags=["system"])
def health():
    # Liveness only. This deliberately does not imply database readiness.
    return {"status": "ok", "service": "touros-ai-team-api", "environment": settings.app_env}


@app.get(f"{settings.api_prefix}/orchestrator", tags=["registry"])
def get_orchestrator(user=Depends(current_user)):
    return ORCHESTRATOR


@app.get(f"{settings.api_prefix}/agents", tags=["registry"])
def list_agents(user=Depends(current_user)):
    return {"count": len(AGENTS), "agents": AGENTS, "human_ceo": HUMAN_CEO}


@app.get(f"{settings.api_prefix}/agents/{{agent_code}}", tags=["registry"])
def get_agent(agent_code: str, user=Depends(current_user)):
    agent = AGENT_BY_CODE.get(agent_code.upper())
    if not agent:
        raise HTTPException(status_code=404, detail="AI agent not found")
    return agent


@app.post(f"{settings.api_prefix}/agents/{{agent_code}}/permission-check", tags=["rbac"])
def check_agent_permission(
    payload: PermissionCheck,
    agent_code: str,
    user=Depends(current_user),
    tenant_header: str | None = Header(default=None, alias="X-Tenant-ID"),
):
    tenant_id = parse_tenant_id(tenant_header)
    try:
        with connection(user) as conn:
            require_tenant_member(conn, tenant_id)
            agent = resolve_agent(conn, agent_code)
            require_active_assignment(conn, tenant_id, agent["id"])
            row = conn.execute(
                "SELECT public.agent_has_permission(%s, %s, %s) AS allowed",
                (tenant_id, agent["id"], payload.permission_code),
            ).fetchone()
            return {
                "tenant_id": str(tenant_id),
                "agent_code": agent["code"],
                "permission_code": payload.permission_code,
                "authorized": bool(row and row["allowed"]),
            }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Permission check unavailable")


@app.post(f"{settings.api_prefix}/tasks", tags=["tasks"], status_code=201)
def create_task(
    payload: TaskCreate,
    user=Depends(current_user),
    tenant_header: str | None = Header(default=None, alias="X-Tenant-ID"),
    request_id: str | None = Header(default=None, alias="X-Request-ID"),
):
    tenant_id = parse_tenant_id(tenant_header)
    try:
        with connection(user) as conn:
            require_tenant_member(conn, tenant_id)
            agent = resolve_agent(conn, payload.assigned_agent_code)
            require_active_assignment(conn, tenant_id, agent["id"])

            row = conn.execute(
                """INSERT INTO public.tasks
                   (tenant_id, title, description, assigned_agent_id, created_by,
                    priority, requires_human_approval)
                   VALUES (%s, %s, %s, %s, %s, %s, true)
                   RETURNING id, title, description, status, priority,
                             requires_human_approval, created_at""",
                (
                    tenant_id,
                    payload.title,
                    payload.description,
                    agent["id"],
                    user["user_id"],
                    payload.priority,
                ),
            ).fetchone()

            conn.execute(
                """SELECT public.record_api_audit_event(
                       %s, 'task.created', 'task', %s, %s, %s
                   )""",
                (
                    tenant_id,
                    str(row["id"]),
                    request_id,
                    Jsonb({"assigned_agent_code": agent["code"], "requires_human_approval": True}),
                ),
            )
            return {
                "id": str(row["id"]),
                "title": row["title"],
                "description": row["description"],
                "status": row["status"],
                "priority": row["priority"],
                "requires_human_approval": row["requires_human_approval"],
                "created_at": row["created_at"],
                "assigned_agent_code": agent["code"],
            }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Could not persist task")


@app.get(f"{settings.api_prefix}/tasks", tags=["tasks"])
def list_tasks(
    user=Depends(current_user),
    tenant_header: str | None = Header(default=None, alias="X-Tenant-ID"),
):
    tenant_id = parse_tenant_id(tenant_header)
    try:
        with connection(user) as conn:
            require_tenant_member(conn, tenant_id)
            rows = conn.execute(
                """SELECT t.id, t.title, t.status, t.priority,
                          a.code AS assigned_agent_code, t.created_at
                   FROM public.tasks t
                   LEFT JOIN public.agents a ON a.id = t.assigned_agent_id
                   WHERE t.tenant_id = %s
                   ORDER BY t.created_at DESC LIMIT 100""",
                (tenant_id,),
            ).fetchall()
            return {
                "items": [
                    {
                        "id": str(row["id"]),
                        "title": row["title"],
                        "status": row["status"],
                        "priority": row["priority"],
                        "assigned_agent_code": row["assigned_agent_code"],
                        "created_at": row["created_at"],
                    }
                    for row in rows
                ]
            }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Could not retrieve tasks")


@app.post(f"{settings.api_prefix}/permission-change-requests", tags=["rbac"], status_code=201)
def request_permission_change(
    payload: PermissionChangeRequest,
    user=Depends(current_user),
    tenant_header: str | None = Header(default=None, alias="X-Tenant-ID"),
):
    tenant_id = parse_tenant_id(tenant_header)
    try:
        with connection(user) as conn:
            require_tenant_member(conn, tenant_id)
            agent = resolve_agent(conn, payload.agent_code)
            require_active_assignment(conn, tenant_id, agent["id"])
            row = conn.execute(
                """SELECT public.request_agent_permission_change(
                       %s, %s, %s, %s, %s
                   ) AS approval_id""",
                (
                    tenant_id,
                    agent["id"],
                    payload.permission_code,
                    payload.enabled,
                    payload.reason,
                ),
            ).fetchone()
            return {
                "approval_id": str(row["approval_id"]),
                "status": "pending",
                "message": "Permission change is pending explicit Archon approval",
            }
    except HTTPException:
        raise
    except Exception as exc:
        # Do not leak database internals or SQL details to clients.
        raise HTTPException(status_code=400, detail="Could not create permission-change request") from exc


@app.get(f"{settings.api_prefix}/approvals", tags=["approvals"])
def list_approvals(
    user=Depends(current_user),
    tenant_header: str | None = Header(default=None, alias="X-Tenant-ID"),
):
    tenant_id = parse_tenant_id(tenant_header)
    try:
        with connection(user) as conn:
            require_tenant_member(conn, tenant_id)
            rows = conn.execute(
                """SELECT id, task_id, requested_action, requested_by_agent_id,
                          status, decided_by, decision_note, decided_at, created_at
                   FROM public.approvals
                   WHERE tenant_id = %s
                   ORDER BY created_at DESC LIMIT 100""",
                (tenant_id,),
            ).fetchall()
            return {"items": [{**row, "id": str(row["id"]), "task_id": str(row["task_id"]),
                               "requested_by_agent_id": str(row["requested_by_agent_id"]) if row["requested_by_agent_id"] else None,
                               "decided_by": str(row["decided_by"]) if row["decided_by"] else None}
                              for row in rows]}
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Could not retrieve approvals")


@app.post(f"{settings.api_prefix}/approvals/{{approval_id}}/decision", tags=["approvals"])
def decide_approval(
    approval_id: UUID,
    payload: ApprovalDecision,
    user=Depends(current_user),
    tenant_header: str | None = Header(default=None, alias="X-Tenant-ID"),
):
    tenant_id = parse_tenant_id(tenant_header)
    try:
        with connection(user) as conn:
            require_tenant_member(conn, tenant_id)
            approval_scope = conn.execute(
                "SELECT tenant_id FROM public.approvals WHERE id = %s",
                (approval_id,),
            ).fetchone()
            if not approval_scope or approval_scope["tenant_id"] != tenant_id:
                raise HTTPException(status_code=404, detail="Approval not found in selected tenant")
            result = conn.execute(
                """SELECT d.id, d.tenant_id, d.status, d.decided_by, d.decided_at
                   FROM public.decide_approval(%s, %s, %s) AS d""",
                (approval_id, payload.decision, payload.decision_note),
            ).fetchone()
            # The database function independently verifies active Archon status
            # against the approval's actual tenant; header cannot override it.
            return {
                "approval_id": str(result["id"]),
                "tenant_id": str(result["tenant_id"]),
                "status": result["status"],
                "decided_by": str(result["decided_by"]),
                "decided_at": result["decided_at"],
            }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=403, detail="Approval decision denied or unavailable")
