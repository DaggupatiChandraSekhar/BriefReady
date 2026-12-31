
import unittest

from engine.rules import run_rules, analyze_request
from engine.decision_catalog import detect_missing_decisions


class TestRequirementExtractionQuality(unittest.TestCase):

    def get_findings(self, text):
        return run_rules(text).findings

    def labels(self, text):
        return [
            item.finding.label.lower()
            for item in self.get_findings(text)
        ]

    def missing_keys(self, text):
        return {
            item.key
            for item in detect_missing_decisions(text)
        }

    def test_explicit_short_requirement_is_confirmed(self):
        findings = self.get_findings("Build a website.")

        website = next(
            item for item in findings
            if item.finding.category == "deliverable"
        )

        self.assertEqual(website.status, "confirmed")

    def test_excluded_payment_is_not_positive_feature(self):
        findings = self.get_findings(
            "Build a website with online ordering, "
            "but do not include payment processing."
        )

        payment_features = [
            item for item in findings
            if item.finding.category == "feature"
            and "payment" in item.finding.label.lower()
        ]

        self.assertEqual(payment_features, [])

    def test_online_ordering_is_confirmed(self):
        findings = self.get_findings(
            "Build a website with online ordering."
        )

        ordering = next(
            item for item in findings
            if "online ordering" in item.finding.label.lower()
        )

        self.assertEqual(ordering.status, "confirmed")

    def test_mobile_platforms_are_extracted(self):
        labels = self.labels(
            "We need a mobile app for iOS and Android."
        )

        self.assertTrue(
            any("ios" in label and "android" in label for label in labels)
        )

    def test_appointment_booking_and_reminders_are_extracted(self):
        labels = self.labels(
            "Users can book appointments and receive email reminders."
        )

        self.assertTrue(
            any("appointment" in label for label in labels)
        )

        self.assertTrue(
            any("email reminders" in label for label in labels)
        )

    def test_dashboard_and_sales_reporting_are_extracted(self):
        labels = self.labels(
            "Build a dashboard showing monthly sales "
            "and export reports to CSV."
        )

        self.assertTrue(
            any("dashboard" in label for label in labels)
        )

        self.assertTrue(
            any("monthly sales" in label for label in labels)
        )

    def test_csv_format_is_preserved(self):
        findings = self.get_findings(
            "Export reports to CSV."
        )

        self.assertTrue(
            any(
                "csv" in item.finding.evidence.lower()
                for item in findings
            ),
            "The CSV format should be preserved in extracted evidence."
        )

    def test_vague_quality_terms_are_detected(self):
        result = run_rules(
            "Create a modern, clean website for a small bakery."
        )

        terms = [
            item.term.lower()
            for item in result.ambiguities
        ]

        self.assertIn("modern", terms)
        self.assertIn("clean", terms)

    def test_hedged_deadline_is_not_confirmed(self):
        findings = self.get_findings(
            "Launch maybe next month."
        )

        deadline = next(
            item for item in findings
            if item.finding.category == "deadline"
        )

        self.assertEqual(deadline.status, "unclear")

    def test_conflicting_deadlines_are_both_unclear(self):
        result = run_rules(
            "Launch in two weeks, or maybe next month."
        )

        deadlines = [
            item for item in result.findings
            if item.finding.category == "deadline"
        ]

        self.assertEqual(len(deadlines), 2)

        for deadline in deadlines:
            self.assertEqual(deadline.status, "unclear")

        self.assertEqual(
            {item.finding.evidence.strip() for item in deadlines},
            {"in two weeks", "maybe next month"},
        )

        self.assertEqual(len(result.contradictions), 1)

        contradiction = result.contradictions[0]

        self.assertEqual(contradiction.category, "deadline")
        self.assertEqual(contradiction.first_quote, "in two weeks")
        self.assertEqual(contradiction.second_quote, "maybe next month")

    def test_single_deadline_has_no_contradiction(self):
        result = run_rules("Launch in two weeks.")

        self.assertEqual(result.contradictions, [])

        deadline = next(
            item for item in result.findings
            if item.finding.category == "deadline"
        )

        self.assertEqual(deadline.status, "confirmed")

    def test_website_booking_keeps_website_decisions(self):
        missing = run_rules(
            "Build a website with appointment booking."
        ).missing_decisions

        keys = {item.key for item in missing}

        self.assertIn("website_pages", keys)
        self.assertIn("hosting_domain", keys)
        self.assertIn("booking_availability", keys)

    def test_website_and_mobile_app_keep_both_decision_groups(self):
        missing = run_rules(
            "Build a website and mobile app."
        ).missing_decisions

        keys = {item.key for item in missing}

        self.assertIn("website_pages", keys)
        self.assertIn("hosting_domain", keys)
        self.assertIn("mobile_platforms", keys)
        self.assertIn("publishing", keys)

    def test_excluded_payment_is_not_missing(self):
        missing = self.missing_keys(
            "Build a website. Do not include payment processing."
        )

        self.assertNotIn("payment_rules", missing)

    def test_undecided_payment_remains_missing(self):
        missing = self.missing_keys(
            "Build a website. Payment options are not decided yet."
        )

        self.assertIn("payment_rules", missing)

    def test_unspecified_payment_remains_missing(self):
        missing = self.missing_keys(
            "Build a website."
        )

        self.assertIn("payment_rules", missing)

    def test_explicit_payment_method_is_not_missing(self):
        missing = self.missing_keys(
            "Build a website that accepts online payments."
        )

        self.assertNotIn("payment_rules", missing)

    # Bakery-specific regression tests

    def test_bakery_objective_is_not_asked_as_missing(self):
        text = (
            "I need a modern website for my bakery. "
            "It should have a homepage, menu and contact page. "
            "Customers should be able to order cakes online. "
            "I need it quickly."
        )

        missing = self.missing_keys(text)

        self.assertNotIn("objective", missing)

        result = analyze_request(text, assisted=False)

        questions = [
            item["text"].lower()
            for item in result["questions"]
        ]

        self.assertFalse(
            any("project objective" in question for question in questions),
            "The engine should not ask for the already stated bakery objective."
        )

    def test_bakery_online_ordering_is_not_asked_again(self):
        text = (
            "I need a modern website for my bakery. "
            "It should have a homepage, menu and contact page. "
            "Customers should be able to order cakes online. "
            "I need it quickly."
        )

        result = analyze_request(text, assisted=False)

        questions = [
            item["text"].lower()
            for item in result["questions"]
        ]

        self.assertFalse(
            any(
                "website features" in question
                or "what features" in question
                for question in questions
            ),
            "The engine should not ask a generic feature question "
            "when online ordering is already specified."
        )

    def test_bakery_quickly_generates_specific_deadline_clarification(self):
        text = (
            "I need a modern website for my bakery. "
            "It should have a homepage, menu and contact page. "
            "Customers should be able to order cakes online. "
            "I need it quickly."
        )

        result = analyze_request(text, assisted=False)

        questions = [
            item["text"].lower()
            for item in result["questions"]
        ]

        self.assertTrue(
            any("quickly" in question for question in questions),
            "The unclear word 'quickly' should generate a clarification."
        )

        self.assertFalse(
            any(
                "project deadline" in question
                and "quickly" not in question
                for question in questions
            ),
            "The engine should not ask a generic deadline question "
            "when 'quickly' is already identified as unclear."
        )

    def test_bakery_online_ordering_has_no_duplicate_acceptance_criterion(self):
        text = (
            "I need a modern website for my bakery. "
            "It should have a homepage, menu and contact page. "
            "Customers should be able to order cakes online. "
            "I need it quickly."
        )

        findings = self.get_findings(text)

        features = [
            item for item in findings
            if item.finding.category == "feature"
            and "order cakes online" in item.finding.label.lower()
        ]

        acceptance_criteria = [
            item for item in findings
            if item.finding.category == "acceptance_criteria"
            and "order cakes online" in item.finding.label.lower()
        ]

        self.assertTrue(
            features,
            "Online cake ordering should remain a feature finding."
        )

        self.assertEqual(
            acceptance_criteria,
            [],
            "Online ordering should not be duplicated as an acceptance criterion."
        )


if __name__ == "__main__":
    unittest.main()
