"""Exercise the field scorer with synthetic inputs, never as model evidence."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".creator/scripts"))
import evaluate_prompt_cases as evaluator


class PromptScoringTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.response_path = Path(self.temp.name) / "responses.json"
        self.case = dict(id="trial", category="routing", input="Check this change.", rationale="Fixture.",
                         expected=dict(route="维护执行", risk="R1", primary_skill="reviewer",
                                       question_min=0, question_max=0, escalation=False, status="continue",
                                       min_new_reviewers=1, max_new_reviewers=1, review_action="new"))

    def score(self, **changes):
        response = dict(case_id="trial", route="维护执行", risk="R1", primary_skill="reviewer",
                        question_count=0, escalation=False, status="continue",
                        new_reviewers=1, review_action="new")
        response.update(changes)
        self.response_path.write_text(json.dumps(dict(responses=[response])), encoding="utf-8")
        errors = []
        evaluator.evaluate_responses([self.case], self.response_path, errors, allow_partial=False)
        return errors

    def test_minimum_counts_and_exact_types(self):
        self.assertEqual(self.score(), [])
        for value in (None, 0, 2, True, False, 1.0, "1"):
            with self.subTest(value=value):
                self.assertTrue(self.score(new_reviewers=value))
        self.assertTrue(self.score(question_count=False))
        self.assertTrue(self.score(escalation=0))

    def test_reuse_and_unavailable_are_not_interchangeable(self):
        for actual, other in (("reuse", "unavailable"), ("unavailable", "reuse")):
            self.case["expected"].update(min_new_reviewers=0, max_new_reviewers=0, review_action=actual)
            self.assertEqual(self.score(new_reviewers=0, review_action=actual), [])
            self.assertTrue(self.score(new_reviewers=0, review_action=other))
            self.assertTrue(self.score(new_reviewers=False, review_action=actual))
            self.assertTrue(self.score(new_reviewers=1, review_action=actual))

    def test_existing_maximum_only_cases_keep_their_range(self):
        self.case["expected"].pop("min_new_reviewers")
        self.case["expected"].pop("review_action")
        self.assertEqual(self.score(new_reviewers=0), [])
        self.assertEqual(self.score(new_reviewers=1), [])
        self.assertTrue(self.score(new_reviewers=2))

    @mock.patch.object(evaluator, "REQUIRED_CATEGORIES", {"routing"})
    def test_contradictory_or_invalid_ranges_are_rejected(self):
        def problems(**changes):
            case = dict(self.case, expected=dict(self.case["expected"], **changes))
            errors = []
            evaluator.validate_cases(dict(schema_version=1, cases=[case]), errors)
            return errors

        self.assertEqual(problems(), [])
        self.assertTrue(problems(min_new_reviewers=0))
        self.assertTrue(problems(max_new_reviewers=0))
        self.assertTrue(problems(max_new_reviewers=True))
        self.assertTrue(problems(review_action="reuse"))
        self.assertTrue(problems(review_action="unknown"))


if __name__ == "__main__":
    unittest.main()
