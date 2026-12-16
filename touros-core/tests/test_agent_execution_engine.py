import unittest
from runtime_sim.agent_executor import execute_agent_task, ROLE_OUTPUTS

class AgentExecutionTests(unittest.TestCase):

    def test_all_14_ai_profiles_present(self):
        self.assertEqual(len(ROLE_OUTPUTS), 14)
        self.assertNotIn("ARCHON", ROLE_OUTPUTS)

    def test_each_profile_returns_structured_draft(self):
        for code in ROLE_OUTPUTS:
            result = execute_agent_task({
                "assigned_agent": code,
                "title": "Test task",
                "description": "Test instruction",
            })
            self.assertEqual(result["agent_code"], code)
            self.assertEqual(result["execution_mode"], "local_rules_template")
            self.assertTrue(result["requires_human_review"])
            self.assertGreaterEqual(len(result["sections"]), 3)

    def test_research_does_not_claim_external_verification(self):
        result = execute_agent_task({
            "assigned_agent": "EREUNA",
            "title": "Riset pasar",
            "description": "Riset peluang pasar Muslim Tour",
        })
        self.assertEqual(
            result["evidence_status"],
            "not_verified_external_sources_unavailable"
        )
        self.assertIn(
            "Temuan terverifikasi",
            [s["heading"] for s in result["sections"]]
        )

    def test_unknown_agent_rejected(self):
        with self.assertRaises(ValueError):
            execute_agent_task({
                "assigned_agent": "ARCHON",
                "title": "Test",
                "description": "Test"
            })

if __name__ == "__main__":
    unittest.main()
