import json
import tempfile
import unittest
from pathlib import Path

from report_generator import fetch_report_data, format_report, generate_report


class ReportGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.data = {
            "project": "Test Project",
            "reporting_period": "Monday-Friday",
            "prepared_by": "Tester",
            "overall_status": "Green",
            "executive_summary": "Work is on track.",
            "key_accomplishments": ["Completed one item"],
            "activities_completed": ["Reviewed the output"],
            "risks": [],
            "upcoming_priorities": ["Continue implementation"],
            "support_required": ["None"],
        }

    def test_format_report_contains_required_sections(self):
        report = format_report(self.data)

        self.assertIn("# Weekly Status Report", report)
        self.assertIn("## Key Accomplishments", report)
        self.assertIn("## Risks and Blockers", report)
        self.assertIn("| None |", report)

    def test_fetch_report_data_loads_json_object(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "data.json"
            source.write_text(json.dumps(self.data), encoding="utf-8")

            self.assertEqual(fetch_report_data(source), self.data)

    def test_generate_report_does_not_overwrite_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "data.json"
            output = root / "report.md"
            source.write_text(json.dumps(self.data), encoding="utf-8")

            generate_report(source, output)
            with self.assertRaises(FileExistsError):
                generate_report(source, output)


if __name__ == "__main__":
    unittest.main()
