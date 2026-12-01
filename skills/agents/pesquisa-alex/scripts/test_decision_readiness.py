"""Regression tests for Researchy's decision-ready checks."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from validate_research import validate


class DecisionReadinessTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.corpus = self.root / "corpus"
        self.corpus.mkdir()
        self.source = self.corpus / "tool-a.md"
        self.quote = "The reporting module exports CSV."
        self.source.write_text(
            f"## Overview\n\nThe reporting module is included.\n\n"
            f"## Export formats\n\n{self.quote}\n",
            encoding="utf-8",
        )
        self.question = {"question_id": "Q01", "question_text": "Which tools export CSV?"}
        self.outline = {"decision_questions": [self.question], "items": [{"item_id": "A"}]}
        self.claim = {
            "claim_id": "C01", "claim_text": self.quote, "critical": True,
            "criticality_source": "brief", "claim_role": "answer",
            "decision_question_ids": ["Q01"], "source_id": "S01",
            "evidence_quote": self.quote, "evidence_location": {"line": 7},
            "semantic_support": "full",
            "reviewed_by": {
                "type": "human", "id": "sample-reviewer",
                "protocol": "fixture", "reviewed_at": "2026-12-01",
            },
        }
        self.result = {
            "item_id": "A", "item_name": "Tool A", "fields": {},
            "sources": [{"source_id": "S01", "path": self.source.name}],
            "critical_claims": [self.claim],
        }

    def check(self, *other_results):
        paths = []
        for result in (self.result, *other_results):
            path = self.root / f"{result['item_id']}.json"
            path.write_text(json.dumps(result), encoding="utf-8")
            paths.append(path)
        return validate(self.outline, {}, paths, self.corpus, False, outline_dir=self.root)

    def register_source(self):
        manifest = self.root / "source-manifest.json"
        manifest.write_text(json.dumps({"sources": [{
            "source_id": "S01", "acquisition_status": "acquired",
            "local_path": self.source.name,
            "sha256": hashlib.sha256(self.source.read_bytes()).hexdigest(),
        }]}), encoding="utf-8")
        self.outline["source_manifest"] = manifest.name

    def test_valid_snapshot_and_locations_are_decision_ready(self):
        self.register_source()
        for location in [{"line": 7}, {"line_start": 5, "line_end": 7},
                         {"section": "Export formats", "paragraph": 1}]:
            with self.subTest(location=location):
                self.claim["evidence_location"] = location
                self.assertEqual(self.check()["delivery_status"], "decision_ready")

    def test_literal_quote_at_the_wrong_location_does_not_pass(self):
        for location in [{"section": "Nonexistent", "paragraph": 999},
                         {"section": "Overview", "paragraph": 1},
                         {"line": 3}, {"line_start": 7, "line_end": 999}]:
            with self.subTest(location=location):
                self.claim["evidence_location"] = location
                summary = self.check()
                self.assertEqual(summary["delivery_status"], "draft")
                self.assertFalse(summary["gates"]["all_critical_quotes_passed"])
                self.assertTrue(any("evidence_location" in error for error in summary["errors"]))

    def test_recorded_human_review_is_required(self):
        for review_type in ("model", None):
            with self.subTest(review_type=review_type):
                if review_type is None:
                    self.claim.update(semantic_support="unreviewed", reviewed_by=None)
                else:
                    self.claim["reviewed_by"]["type"] = review_type
                summary = self.check()
                self.assertEqual(summary["delivery_status"], "draft")
                self.assertFalse(summary["gates"]["all_critical_claims_human_reviewed"])

    def test_not_searched_is_open_and_documented_absence_can_close(self):
        self.result["critical_claims"].clear()
        disposition = {"question_id": "Q01", "status": "not_searched"}
        self.result["question_dispositions"] = [disposition]
        self.assertEqual(self.check()["unresolved_question_ids"], ["Q01"])
        disposition["status"] = "not_found"
        self.assertEqual(self.check()["delivery_status"], "draft")
        disposition["notes"] = "Searched the export documentation and found no qualifying evidence."
        self.assertEqual(self.check()["delivery_status"], "decision_ready")

    def test_each_applicable_item_needs_an_answer_or_resolved_absence(self):
        self.outline["items"].append({"item_id": "B"})
        other = {"item_id": "B", "item_name": "Tool B"}
        self.assertTrue(any("applies_to" in error for error in self.check(other)["errors"]))
        self.question["applies_to"] = "all_items"
        self.assertEqual(self.check(other)["unresolved_question_items"], [
            {"question_id": "Q01", "item_id": "B"},
        ])
        other["question_dispositions"] = [{
            "question_id": "Q01", "status": "not_found",
            "notes": "Reviewed all documented export formats.",
        }]
        self.assertEqual(self.check(other)["delivery_status"], "decision_ready")
        self.question["applies_to"] = ["A"]
        self.assertEqual(self.check(other)["delivery_status"], "draft")
        del other["question_dispositions"]
        self.assertEqual(self.check(other)["delivery_status"], "decision_ready")

    def test_unsearched_global_disposition_keeps_the_question_open(self):
        self.outline["items"].append({"item_id": "B"})
        self.question["applies_to"] = "global"
        other = {"item_id": "B", "item_name": "Tool B",
                 "question_dispositions": [{"question_id": "Q01", "status": "not_searched"}]}
        self.assertEqual(self.check(other)["delivery_status"], "draft")

    def test_changed_snapshot_is_rejected_even_when_quote_remains(self):
        self.register_source()
        original = self.source.read_text(encoding="utf-8")
        self.source.write_text(original + "\nNew material outside the cited excerpt.\n", encoding="utf-8")
        summary = self.check()
        self.assertEqual(summary["delivery_status"], "draft")
        self.assertTrue(any("SHA-256" in error for error in summary["errors"]))

    def test_manifest_requires_the_registered_source_and_path(self):
        self.register_source()
        self.result["sources"][0]["source_id"] = self.claim["source_id"] = "S02"
        self.assertTrue(any("not registered" in error for error in self.check()["errors"]))
        alias = self.corpus / "copied.md"
        alias.write_bytes(self.source.read_bytes())
        self.result["sources"][0].update(source_id="S01", path=alias.name)
        self.claim["source_id"] = "S01"
        self.assertTrue(any("corpus path differs" in error for error in self.check()["errors"]))
