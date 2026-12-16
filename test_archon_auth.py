import os
from fastapi.testclient import TestClient
from runtime_sim.app import app

os.environ.pop("TOUROS_ARCHON_TOKEN", None)

with TestClient(app) as client:
    r = client.post(
        "/orchestrator/proposals/test-id/approve",
        json={"decision": "APPROVE", "approval_note": "Test"}
    )
    print("NO TOKEN:", r.status_code, r.json())

    os.environ["TOUROS_ARCHON_TOKEN"] = "invalid-test-token"
    r = client.post(
        "/orchestrator/proposals/test-id/approve",
        headers={"Authorization": "Bearer wrong-token"},
        json={"decision": "APPROVE", "approval_note": "Test"}
    )
    print("WRONG TOKEN:", r.status_code, r.json())

    r = client.post(
        "/orchestrator/proposals/test-id/reject",
        json={"reason": "Test"}
    )
    print("REJECT WITHOUT TOKEN:", r.status_code, r.json())

os.environ.pop("TOUROS_ARCHON_TOKEN", None)
