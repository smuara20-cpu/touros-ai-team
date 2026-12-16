import asyncio
import uuid
from datetime import datetime, timezone
from .registry import AGENT_BY_CODE
from .agent_executor import execute_agent_task

TASKS = {}
EVENTS = []
QUEUE = asyncio.Queue()

def emit(event_type, payload):
    EVENTS.append({
        "event_id": str(uuid.uuid4()),
        "event_type": event_type,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **payload,
    })
    if len(EVENTS) > 500:
        del EVENTS[:-500]

async def worker():
    while True:
        task_id = await QUEUE.get()
        task = TASKS.get(task_id)
        if not task:
            QUEUE.task_done()
            continue
        try:
            task["status"] = "in_progress"
            task["started_at"] = datetime.now(timezone.utc).isoformat()
            emit("task.started", {"task_id": task_id, "agent_code": task["assigned_agent"]})
            await asyncio.sleep(0.15)
            artifact = execute_agent_task(task)
            task["work_product"] = artifact
            task["result"] = (
                f"[DRAFT LOKAL] {task['assigned_agent']} menghasilkan "
                f"artefak terstruktur '{artifact['artifact_type']}'. "
                "Konten masih berupa kerangka berbasis aturan lokal dan memerlukan "
                "data/sumber serta pemeriksaan manusia."
            )
            task["status"] = "review"
            task["completed_at"] = datetime.now(timezone.utc).isoformat()
            emit("task.artifact_created", {
                "task_id": task_id,
                "agent_code": task["assigned_agent"],
                "artifact_type": artifact["artifact_type"],
            })
            emit("task.review_requested", {"task_id": task_id, "agent_code": task["assigned_agent"]})
        except Exception as exc:
            task["status"] = "blocked"
            task["error"] = str(exc)
            emit("task.failed", {"task_id": task_id, "agent_code": task.get("assigned_agent"), "error": str(exc)})
        finally:
            QUEUE.task_done()

async def create_task(payload):
    requested = payload.requested_agent.upper()
    if requested not in AGENT_BY_CODE:
        raise ValueError("Agent tidak ditemukan dalam registry resmi.")
    task_id = str(uuid.uuid4())
    task = {
        "task_id": task_id,
        "title": payload.title,
        "description": payload.description,
        "requested_agent": requested,
        "assigned_agent": requested,
        "category": payload.category,
        "status": "assigned",
        "result": None,
        "work_product": None,
        "simulation_only": True,
        "execution_mode": "local_rules_template",
        "requires_human_review": True,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    TASKS[task_id] = task
    emit("task.assigned", {"task_id": task_id, "agent_code": requested})
    await QUEUE.put(task_id)
    return task
