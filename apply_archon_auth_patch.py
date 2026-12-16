from pathlib import Path
import shutil

app_path = Path("touros-core/runtime_sim/app.py")
orch_path = Path("touros-core/runtime_sim/orchestrator.py")

app = app_path.read_text(encoding="utf-8")
orch = orch_path.read_text(encoding="utf-8")

def replace_once(source, old, new, label):
    count = source.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected 1 match, found {count}")
    return source.replace(old, new, 1)

# app.py
updated = app
updated = replace_once(
    updated,
    "import asyncio\nfrom fastapi import FastAPI, HTTPException",
    "import asyncio\nimport os\nimport hmac\nfrom fastapi import FastAPI, HTTPException, Header",
    "FastAPI imports"
)
updated = replace_once(
    updated,
    "from .engine import TASKS, EVENTS, QUEUE, worker, create_task",
    "from .engine import TASKS, EVENTS, QUEUE, worker, create_task, emit",
    "engine import"
)
updated = replace_once(
    updated,
    '    allow_headers=["Content-Type"],',
    '    allow_headers=["Content-Type", "Authorization"],',
    "CORS headers"
)
updated = replace_once(
    updated,
    '\n@app.get("/health")',
    '''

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


@app.get("/health")''',
    "Archon authentication helper"
)
updated = replace_once(
    updated,
    '        "production_approval_auth": False,',
    '        "production_approval_auth": False,\\n'
    '        "local_archon_auth_configured": bool(os.environ.get("TOUROS_ARCHON_TOKEN")),',
    "health auth indicator"
)
updated = replace_once(
    updated,
    '''@app.post("/orchestrator/proposals/{proposal_id}/approve")
async def approve_plan(proposal_id: str, payload: ProposalDecision):
    try:
        return await approve_proposal(proposal_id, payload.decision, payload.approval_note)
    except ValueError as exc:
        raise HTTPException(400, str(exc))

@app.post("/orchestrator/proposals/{proposal_id}/reject")
def reject_plan(proposal_id: str, payload: ProposalRejection):
    try:
        return reject_proposal(proposal_id, payload.reason)
    except ValueError as exc:
        raise HTTPException(400, str(exc))
''',
    '''@app.post("/orchestrator/proposals/{proposal_id}/approve")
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
''',
    "approval and rejection routes"
)

# orchestrator.py
orch_updated = replace_once(
    orch,
    'async def approve_proposal(proposal_id: str, decision: str, approval_note: str = ""):',
    'async def approve_proposal(\\n'
    '    proposal_id: str, decision: str, approval_note: str = "", approved_by: str = ""\\n'
    '):',
    "approval function signature"
)
orch_updated = replace_once(
    orch_updated,
    '    if decision != "APPROVE":',
    '    if approved_by != "ARCHON":\\n'
    '        raise ValueError("Identitas Archon belum terverifikasi.")\\n'
    '    if decision != "APPROVE":',
    "verified approver guard"
)
orch_updated = replace_once(
    orch_updated,
    '    proposal["approved_by"] = "ARCHON_ASSERTED_BY_LOCAL_OPERATOR"',
    '    proposal["approved_by"] = approved_by',
    "approved_by assignment"
)

# Validate all transformations before writing.
for path in (app_path, orch_path):
    backup = path.with_suffix(path.suffix + ".pre-archon-auth.bak")
    if not backup.exists():
        shutil.copy2(path, backup)

app_path.write_text(updated, encoding="utf-8")
orch_path.write_text(orch_updated, encoding="utf-8")

print("PATCH APPLIED")
print("Backup:", app_path.with_suffix(".py.pre-archon-auth.bak"))
print("Backup:", orch_path.with_suffix(".py.pre-archon-auth.bak"))
