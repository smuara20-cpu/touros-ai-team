from contextlib import asynccontextmanager
import asyncio
import os
import hmac
from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from .registry import AGENTS, AGENT_BY_CODE
from .schemas import TaskCreate
from .orchestrator_schemas import ProposalCreate, ProposalDecision, ProposalRejection
from .orchestrator import (
    PROPOSALS, create_proposal, approve_proposal, reject_proposal
)
from .engine import TASKS, EVENTS, QUEUE, worker, create_task, emit

@asynccontextmanager
async def lifespan(app: FastAPI):
    worker_task = asyncio.create_task(worker())
    yield
    worker_task.cancel()
    try:
        await worker_task
    except asyncio.CancelledError:
        pass

app = FastAPI(
    title="TOUROS Agent Runtime — Sophia Orchestrator Simulation",
    version="0.2.0",
    description="Simulation only. No model calls, database writes, or external actions.",
    lifespan=lifespan,
)

# LOCAL SIMULATION ONLY: allow the file:// Virtual HQ prototype to read this local API.
# Do not expose this unauthenticated CORS configuration to a network or production host.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


def require_archon(authorization: str | None) -> str:
    expected = os.environ.get("TOUROS_ARCHON_TOKEN", "")
    if not expected:
        raise HTTPException(
            status_code=503,
            detail="Archon authentication belum dikonfigurasi pada runtime."
        )

    scheme, separator, supplied = (authorization or "").partition(" ")
    if (
        not separator
        or scheme.lower() != "bearer"
        or not supplied
        or not hmac.compare_digest(supplied, expected)
    ):
        raise HTTPException(
            status_code=401,
            detail="Autentikasi Archon tidak valid."
        )
    return "ARCHON"


@app.get("/health")
def health():
    return {
        "status": "ok",
        "mode": "simulation",
        "orchestrator": "SOPHIA",
        "model_calls": False,
        "database_writes": False,
        "external_actions": False,
        "production_approval_auth": False,
        "local_archon_auth_configured": bool(os.environ.get("TOUROS_ARCHON_TOKEN")),
        "virtual_hq_bridge": True,
        "cors_scope": "local_simulation_only",
        "agents_loaded": len(AGENTS),
    }

@app.get("/agents")
def list_agents():
    return {"mode": "simulation", "count": len(AGENTS), "agents": AGENTS}

@app.get("/agents/{code}")
def get_agent(code: str):
    agent = AGENT_BY_CODE.get(code.upper())
    if not agent:
        raise HTTPException(404, "Agent tidak ditemukan")
    return agent

@app.get("/events")
def list_events(limit: int = 100):
    return {"events": EVENTS[-max(1, min(limit, 500)):]}

@app.get("/tasks")
def list_tasks():
    return {"mode": "simulation", "tasks": list(TASKS.values())}

@app.post("/tasks")
async def submit_task(payload: TaskCreate):
    try:
        task = await create_task(payload)
        return task
    except ValueError as exc:
        raise HTTPException(400, str(exc))

@app.get("/tasks/{task_id}")
def get_task(task_id: str):
    task = TASKS.get(task_id)
    if not task:
        raise HTTPException(404, "Task tidak ditemukan")
    return task

@app.post("/orchestrator/proposals")
def propose_plan(payload: ProposalCreate):
    try:
        return create_proposal(payload.instruction)
    except ValueError as exc:
        raise HTTPException(400, str(exc))

@app.get("/orchestrator/proposals")
def list_proposals():
    return {"mode": "simulation", "orchestrator": "SOPHIA", "proposals": list(PROPOSALS.values())}

@app.get("/orchestrator/proposals/{proposal_id}")
def get_proposal(proposal_id: str):
    proposal = PROPOSALS.get(proposal_id)
    if not proposal:
        raise HTTPException(404, "Proposal tidak ditemukan")
    return proposal

@app.post("/orchestrator/proposals/{proposal_id}/approve")
async def approve_plan(
    proposal_id: str,
    payload: ProposalDecision,
    authorization: str | None = Header(default=None),
):
    approved_by = require_archon(authorization)
    try:
        result = await approve_proposal(
            proposal_id, payload.decision, payload.approval_note, approved_by
        )
        emit("proposal.approved", {
            "proposal_id": proposal_id,
            "approved_by": approved_by,
        })
        return result
    except ValueError as exc:
        raise HTTPException(400, str(exc))


@app.post("/orchestrator/proposals/{proposal_id}/reject")
def reject_plan(
    proposal_id: str,
    payload: ProposalRejection,
    authorization: str | None = Header(default=None),
):
    rejected_by = require_archon(authorization)
    try:
        result = reject_proposal(proposal_id, payload.reason)
        emit("proposal.rejected", {
            "proposal_id": proposal_id,
            "rejected_by": rejected_by,
        })
        return result
    except ValueError as exc:
        raise HTTPException(400, str(exc))

@app.get("/")
def root():
    return {
        "name": "TOUROS Agent Runtime",
        "mode": "simulation",
        "orchestrator": "SOPHIA",
        "docs": "/docs",
        "warning": "Local simulation only. Not connected to production systems.",
    }
