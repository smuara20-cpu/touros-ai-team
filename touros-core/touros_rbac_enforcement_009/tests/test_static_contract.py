from pathlib import Path
import ast
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "apps" / "api" / "app"


class RBACStaticContractTests(unittest.TestCase):
    def test_registry_contains_all_14_ai_agents_and_not_archon(self):
        tree = ast.parse((APP / "registry.py").read_text(encoding="utf-8"))
        agents_node = next(n for n in tree.body if isinstance(n, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "AGENTS" for t in n.targets
        ))
        agents = ast.literal_eval(agents_node.value)
        self.assertEqual(len(agents), 14)
        self.assertEqual(agents[0]["code"], "SOPHIA")
        self.assertNotIn("ARCHON", {a["code"] for a in agents})

    def test_task_create_does_not_accept_client_approval_override(self):
        source = (APP / "schemas.py").read_text(encoding="utf-8")
        task_create = source.split("class TaskCreate", 1)[1].split("class PermissionCheck", 1)[0]
        declared_fields = [line.strip().split(":", 1)[0] for line in task_create.splitlines()
                           if ":" in line and not line.lstrip().startswith("#")]
        self.assertNotIn("requires_human_approval", declared_fields)

    def test_api_requires_explicit_tenant_and_uses_permission_function(self):
        source = (APP / "main.py").read_text(encoding="utf-8")
        self.assertIn('alias="X-Tenant-ID"', source)
        self.assertIn("public.agent_has_permission", source)
        self.assertIn("public.request_agent_permission_change", source)
        self.assertIn("public.decide_approval", source)

    def test_migration_removes_custom_guc_trust(self):
        sql = (ROOT / "database" / "migrations" / "009_backend_rbac_enforcement.sql").read_text(encoding="utf-8")
        self.assertNotIn("touros.approval_decision", sql)
        self.assertIn("current_user <> 'postgres'", sql)
        self.assertIn("Only the registered active Archon", sql)
        self.assertIn("Direct permission changes are disabled", sql)


if __name__ == "__main__":
    unittest.main()
