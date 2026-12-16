import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "database" / "seeds" / "agents.json"

def test_approved_roster_counts_and_reporting():
    data = json.loads(SEED.read_text(encoding="utf-8"))
    specialists = data["specialists"]
    assert data["human_ceo"]["code"] == "ARCHON"
    assert data["orchestrator"]["code"] == "SOPHIA"
    assert len(specialists) == 13
    assert len({agent["code"] for agent in specialists}) == 13

    marketing = [a for a in specialists if a["department"] == "marketing"]
    support = [a for a in specialists if a["department"] != "marketing"]
    assert len(marketing) == 8  # Logos + seven specialists
    assert len(support) == 5
    assert next(a for a in marketing if a["code"] == "LOGOS")["reports_to"] == "SOPHIA"
    assert all(a["reports_to"] == "LOGOS" for a in marketing if a["code"] != "LOGOS")
    assert all(a["reports_to"] == "SOPHIA" for a in support)

def test_approved_gender_assignments():
    data = json.loads(SEED.read_text(encoding="utf-8"))
    by_code = {a["code"]: a for a in data["specialists"]}
    assert by_code["NIBRAS"]["gender"] == "male"
    assert by_code["RIFQ"]["gender"] == "male"
    assert by_code["MIZAN"]["gender"] == "male"
    assert by_code["TIBYAN"]["gender"] == "female"


def test_exact_final_roster_order():
    data = json.loads(SEED.read_text(encoding="utf-8"))
    expected = [
        "EREUNA", "NIBRAS", "LOGOS", "EIKONA", "ZAYYAN", "SIRAJ",
        "NAMI", "RIFQ", "MIZAN", "PROODOS", "BAYAN", "TIBYAN", "GENOSIS"
    ]
    assert [agent["code"] for agent in data["specialists"]] == expected
    assert data["organization"]["approved_final_roster_order"] == ["ARCHON", "SOPHIA"] + expected

def test_all_final_roster_names_and_roles():
    data = json.loads(SEED.read_text(encoding="utf-8"))
    expected = {
        "EREUNA": ("Ereuna", "AI Research Intelligence"),
        "NIBRAS": ("Nibras", "AI Quality Control"),
        "LOGOS": ("Logos", "AI Marketing Manager"),
        "EIKONA": ("Eikona", "AI Social Media Manager"),
        "ZAYYAN": ("Zayyan", "AI Graphic Designer"),
        "SIRAJ": ("Siraj", "AI Video Producer"),
        "NAMI": ("Nami", "AI Digital Marketing Manager"),
        "RIFQ": ("Rifq", "AI Customer Experience"),
        "MIZAN": ("Mizan", "AI Finance & Administration"),
        "PROODOS": ("Proodos", "AI Sales & CRM"),
        "BAYAN": ("Bayan", "AI Content Strategist"),
        "TIBYAN": ("Tibyan", "AI Travel Operations"),
        "GENOSIS": ("Genosis", "AI Business Intelligence"),
    }
    actual = {a["code"]: (a["name"], a["role"]) for a in data["specialists"]}
    assert actual == expected
