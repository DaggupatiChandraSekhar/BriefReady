
import unittest

from engine.rules import run_rules


class TestRulesEngine(unittest.TestCase):

    def test_basic_request_runs(self):
        result = run_rules("Build a bakery website.")
        self.assertIsNotNone(result)
        self.assertIsInstance(result.findings, list)

    def test_empty_request_returns_empty_result(self):
        result = run_rules("")

        self.assertEqual(result.findings, [])
        self.assertEqual(result.ambiguities, [])
        self.assertEqual(result.missing_decisions, [])
        self.assertEqual(result.contradictions, [])

    def test_whitespace_request_returns_empty_result(self):
        result = run_rules("   ")

        self.assertEqual(result.findings, [])
        self.assertEqual(result.missing_decisions, [])

    def test_invalid_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            run_rules(123)

    def test_invalid_assisted_flag_raises_type_error(self):
        with self.assertRaises(TypeError):
            run_rules("Build a bakery website.", assisted="yes")

    def test_rule_findings_have_source_evidence(self):
        text = "Build a bakery website."
        result = run_rules(text)

        for item in result.findings:
            finding = item.finding

            self.assertTrue(finding.evidence)
            self.assertGreater(finding.end, finding.start)
            self.assertEqual(
                text[finding.start:finding.end],
                finding.evidence,
            )

    def test_missing_decisions_are_not_confirmed_findings(self):
        result = run_rules("Build a bakery website.")

        for decision in result.missing_decisions:
            self.assertEqual(decision.status, "missing")
            self.assertEqual(decision.evidence, "Not stated")

    def test_assisted_mode_falls_back_without_api(self):
        result = run_rules(
            "Build a bakery website.",
            assisted=True,
        )

        self.assertIsNotNone(result)
        self.assertIsInstance(result.findings, list)


if __name__ == "__main__":
    unittest.main()
