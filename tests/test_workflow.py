import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from prepare_edition import prepare
from validate_edition import validate


class WorkflowSafeguards(unittest.TestCase):
    def setUp(self):
        self.pilot = json.loads((ROOT / "editions/2026-12-25/edition.json").read_text(encoding="utf-8"))

    def test_archived_pilot_is_complete(self):
        self.assertEqual(validate(self.pilot, ready=True), [])

    def test_broken_source_reference_is_rejected(self):
        self.pilot["stories"][0]["source_ids"] = ["missing-source"]
        self.assertTrue(any("unknown source" in e for e in validate(self.pilot)))

    def test_cutoff_requires_timezone_and_rejects_later_publication(self):
        self.pilot["cutoff"] = "2026-12-25T20:45:00"
        self.assertTrue(any("timezone" in e for e in validate(self.pilot)))
        self.pilot["cutoff"] = "2026-12-25T20:45:00Z"
        self.pilot["sources"][0]["published_at"] = "2026-12-25T20:46:00Z"
        self.assertTrue(any("after the reporting cutoff" in e for e in validate(self.pilot)))

    def test_ready_requires_completed_output_and_review(self):
        self.pilot["gamma"].update(status="pending", url=None)
        self.pilot["review"]["status"] = "draft"
        self.assertEqual(validate(self.pilot), [])
        self.assertEqual(len(validate(self.pilot, ready=True)), 2)

    def test_nonfinite_chart_value_is_rejected(self):
        self.pilot["data_points"][0]["value"] = float("nan")
        self.assertTrue(any("finite number" in e for e in validate(self.pilot)))

    def test_prepare_preserves_existing_run_and_uses_editorial_date(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            # UTC January 1 is still December 31 in Costa Rica.
            folder = prepare("2026-12-31", "2027-01-01T01:00:00Z", "America/Costa_Rica", root)
            original = (folder / "edition.json").read_bytes()
            record = json.loads(original)
            self.assertEqual(validate(record), [])
            self.assertTrue(validate(record, ready=True))
            with self.assertRaises(FileExistsError):
                prepare("2026-12-31", "2027-01-01T01:00:00Z", "America/Costa_Rica", root)
            self.assertEqual((folder / "edition.json").read_bytes(), original)
            with self.assertRaises(ValueError):
                prepare("2027-01-01", "2027-01-01T01:00:00Z", "America/Costa_Rica", root)


if __name__ == "__main__":
    unittest.main()
