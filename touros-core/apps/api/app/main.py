from contextlib import asynccontextmanager
from uuid import UUID
from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from psycopg.rows import dict_row
from .config import settings
from .registry import AGENTS, ORCHESTRATOR
from .schemas import TaskCreate
from .auth import current_user
from .db import connection

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="TOUROS AI TEAM Phase 1 — Core, identity and specialist registry",
    lifespan=lifespan,
)

origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type", "X-Request-ID"],
)

@app.get("/health", tags=["system"])
def health():
    return {"status": "ok", "service": "touros-ai-team-api", "environment": settings.app_env}

@app.get(f"{settings.api_prefix}/orchestrator", tags=["registry"])
def get_orchestrator(user=Depends(current_user)):
    return ORCHESTRATOR

@app.get(f"{settings.api_prefix}/agents", tags=["registry"])
def list_agents(user=Depends(current_user)):
    return {"count": len(AGENTS), "agents": AGENTS}

@app.get(f"{settings.api_prefix}/agents/{{agent_code}}", tags=["registry"])
def get_agent(agent_code: str, user=Depends(current_user)):
    agent = next((a for a in AGENTS if a["code"] == agent_code.upper()), None)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent

def tenant_for_user(user_id: str) -> str:
    try:
        with connection() as conn:
            row = conn.execute(
                "select tenant_id from public.tenant_members where user_id = %s limit 1",
                (user_id,),
            ).fetchone()
            if not row:
                raise HTTPException(status_code=403, detail="User has no tenant membership")
            return str(row[0])
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Database unavailable")

@app.post(f"{settings.api_prefix}/tasks", tags=["tasks"], status_code=201)
def create_task(payload: TaskCreate, user=Depends(current_user), request_id: str | None = Header(default=None, alias="X-Request-ID")):
    agent = next((a for a in AGENTS if a["code"] == payload.assigned_agent_code.upper()), None)
    if not agent:
        raise HTTPException(status_code=422, detail="Unknown specialist agent")
    tenant_id = tenant_for_user(user["user_id"])
    try:
        with connection() as conn:
            row = conn.execute(
                """insert into public.tasks
                   (tenant_id, title, description, assigned_agent_id, created_by, priority, requires_human_approval)
                   select %s, %s, %s, id, %s, %s, %s
                   from public.agents where code = %s
                   returning id, title, description, status, priority, requires_human_approval, created_at""",
                (tenant_id, payload.title, payload.description, user["user_id"],
                 payload.priority, payload.requires_human_approval, agent["code"]),
                ).fetchone()
            if not row:
                raise HTTPException(status_code=500, detail="Agent registry is not seeded in database")
            conn.execute(
                """insert into public.audit_events
                   (tenant_id, actor_user_id, event_type, resource_type, resource_id, request_id, details)
                   values (%s, %s, 'task.created', 'task', %s, %s, %s::jsonb)""",
                (tenant_id, user["user_id"], str(row[0]), request_id,
                 '{"assigned_agent_code":"' + agent["code"] + '"}'),
            )
            return {
                "id": str(row[0]), "title": row[1], "description": row[2],
                "status": row[3], "priority": row[4],
                "requires_human_approval": row[5], "created_at": row[6],
                "assigned_agent_code": agent["code"],
            }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Could not persist task")

@app.get(f"{settings.api_prefix}/tasks", tags=["tasks"])
def list_tasks(user=Depends(current_user)):
    tenant_id = tenant_for_user(user["user_id"])
    try:
        with connection() as conn:
            rows = conn.execute(
                """select t.id, t.title, t.status, t.priority, a.code as assigned_agent_code, t.created_at
                   from public.tasks t left join public.agents a on a.id = t.assigned_agent_id
                   where t.tenant_id = %s order by t.created_at desc limit 100""",
                (tenant_id,),
            ).fetchall()
            return {"items": [
                {"id": str(r[0]), "title": r[1], "status": r[2], "priority": r[3],
                 "assigned_agent_code": r[4], "created_at": r[5]} for r in rows
            ]}
    except Exception:
        raise HTTPException(status_code=503, detail="Could not retrieve tasks")
