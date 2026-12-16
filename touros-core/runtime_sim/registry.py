from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / "agents"

def load_agents():
    records = []
    for path in sorted(AGENTS_DIR.glob("**/agent.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        code = str(data.get("code", "")).upper()
        if not code:
            continue
        records.append({
            "code": code,
            "name": data.get("name", code.title()),
            "role": data.get("role", ""),
            "department": data.get("department", ""),
            "reports_to": data.get("reports_to", ""),
            "gender": data.get("gender", ""),
            "responsibilities": data.get("responsibilities", ""),
            "capabilities": data.get("capabilities") or [],
            "config_path": str(path.relative_to(ROOT)).replace("\\\\", "/"),
        })
    return records

AGENTS = load_agents()
AGENT_BY_CODE = {a["code"]: a for a in AGENTS}
