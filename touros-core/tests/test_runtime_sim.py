from fastapi.testclient import TestClient
from runtime_sim.app import app
from runtime_sim.registry import AGENTS

def test_official_roster_count():
    assert len(AGENTS) == 14

def test_roster_has_sophia_and_no_archon_agent():
    codes = {a["code"] for a in AGENTS}
    assert "SOPHIA" in codes
    assert "ARCHON" not in codes

def test_health_is_simulation_only():
    with TestClient(app) as client:
        data = client.get("/health").json()
        assert data["mode"] == "simulation"
        assert data["model_calls"] is False
        assert data["database_writes"] is False
        assert data["external_actions"] is False

def test_agent_registry_endpoint():
    with TestClient(app) as client:
        data = client.get("/agents").json()
        assert data["count"] == 14
