import json
import io
import tempfile
import unittest
from datetime import date, timedelta, timezone
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout

from filter_reporting_period import (
    ReportingDataError,
    build_report,
    filter_issues,
    load_input,
    main,
    parse_event_reporting_date,
    parse_reporting_date,
)


class ReportingPeriodFilterTests(unittest.TestCase):
    def test_includes_each_supported_event_type_with_auditable_dates(self):
        issue = {
            "key": "PROJ-1",
            "created_at": "2026-12-21",
            "updated_at": "2026-12-22T23:30:00-02:00",
            "resolved_at": None,
            "sprint_membership_changes": [
                {
                    "changed_at": "2026-12-25T01:00:00+02:00",
                    "sprint_id": 7,
                    "sprint_name": "Sprint 7",
                }
            ],
            "summary": "Preserved",
        }

        matching = filter_issues(
            [issue],
            date(2026, 12, 21),
            date(2026, 12, 25),
            timezone.utc,
        )

        self.assertEqual(matching[0]["issue"], issue)
        self.assertEqual(
            [
                (event["event_type"], event["event_date"])
                for event in matching[0]["matched_events"]
            ],
            [
                ("creation", "2026-12-21"),
                ("update", "2026-12-23"),
                ("sprint_membership_change", "2026-12-24"),
            ],
        )
        self.assertEqual(
            matching[0]["matched_events"][2]["sprint_metadata"],
            {"sprint_id": 7, "sprint_name": "Sprint 7"},
        )

    def test_inclusive_boundaries_and_nonmatching_issues(self):
        issues = [
            {"key": "PROJ-1", "created_at": "2026-12-21T00:00:00Z"},
            {"key": "PROJ-2", "resolved_at": "2026-12-25"},
            {"key": "PROJ-3", "updated_at": "2026-12-26"},
            {"key": "PROJ-4"},
        ]

        matching = filter_issues(
            issues,
            date(2026, 12, 21),
            date(2026, 12, 25),
            timezone.utc,
        )

        self.assertEqual(
            [record["issue"]["key"] for record in matching],
            ["PROJ-1", "PROJ-2"],
        )

    def test_naive_timestamps_are_rejected(self):
        with self.assertRaisesRegex(ReportingDataError, "timezone-naive"):
            parse_event_reporting_date(
                "2026-12-21T12:00:00",
                timezone.utc,
                "issue 'PROJ-1'.created_at",
            )

    def test_invalid_event_date_is_rejected_even_if_issue_would_not_match(self):
        with self.assertRaisesRegex(ReportingDataError, "ISO 8601"):
            filter_issues(
                [{"key": "PROJ-1", "created_at": "not-a-date"}],
                date(2026, 12, 21),
                date(2026, 12, 25),
                timezone.utc,
            )

    def test_start_after_end_is_rejected(self):
        with self.assertRaisesRegex(ReportingDataError, "on or before"):
            filter_issues(
                [],
                date(2026, 12, 26),
                date(2026, 12, 25),
                timezone.utc,
            )

    def test_cli_dates_require_zero_padded_iso_date_format(self):
        with self.assertRaisesRegex(ReportingDataError, "YYYY-MM-DD"):
            parse_reporting_date("2026-2-01", "--start-date")

    def test_required_issue_identifiers_and_sprint_dates_are_validated(self):
        for issue, expected_error in (
            ({"created_at": "2026-12-21"}, "key must be a non-empty string"),
            (
                {
                    "key": "PROJ-1",
                    "sprint_membership_changes": [{}],
                },
                "changed_at is required",
            ),
        ):
            with self.subTest(issue=issue):
                with self.assertRaisesRegex(ReportingDataError, expected_error):
                    filter_issues(
                        [issue],
                        date(2026, 12, 21),
                        date(2026, 12, 25),
                        timezone.utc,
                    )

    def test_timestamp_is_compared_in_reporting_timezone(self):
        reporting_timezone = timezone(timedelta(hours=-5))
        event_date = parse_event_reporting_date(
            "2026-12-21T02:00:00Z",
            reporting_timezone,
            "event",
        )

        self.assertEqual(event_date, date(2026, 12, 20))

    def test_build_report_counts_matches_and_preserves_input_issue(self):
        data = {
            "issues": [
                {"key": "PROJ-1", "created_at": "2026-12-21"},
                {"key": "PROJ-2"},
            ]
        }

        report = build_report(
            data,
            date(2026, 12, 21),
            date(2026, 12, 25),
            "UTC",
        )

        self.assertEqual(report["input_issue_count"], 2)
        self.assertEqual(report["matching_issue_count"], 1)
        self.assertEqual(report["matching_issues"][0]["issue"], data["issues"][0])

    def test_input_must_contain_an_issues_array(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_text(json.dumps({"not_issues": []}), encoding="utf-8")

            with self.assertRaisesRegex(ReportingDataError, "'issues' array"):
                load_input(path)

    def test_cli_writes_json_to_stdout_without_modifying_input(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "input.json"
            input_path.write_text(
                json.dumps(
                    {"issues": [{"key": "PROJ-1", "created_at": "2026-12-21"}]}
                ),
                encoding="utf-8",
            )
            original_input = input_path.read_bytes()
            stdout = io.StringIO()

            with redirect_stdout(stdout):
                result = main(
                    [
                        "--input",
                        str(input_path),
                        "--start-date",
                        "2026-12-21",
                        "--end-date",
                        "2026-12-25",
                    ]
                )

            output = json.loads(stdout.getvalue())
            self.assertEqual(result, 0)
            self.assertEqual(output["matching_issue_count"], 1)
            self.assertEqual(input_path.read_bytes(), original_input)

    def test_cli_writes_output_file_and_refuses_to_overwrite_input(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "input.json"
            output_path = Path(directory) / "output.json"
            input_path.write_text(
                json.dumps(
                    {"issues": [{"key": "PROJ-1", "created_at": "2026-12-21"}]}
                ),
                encoding="utf-8",
            )
            original_input = input_path.read_bytes()
            arguments = [
                "--input",
                str(input_path),
                "--start-date",
                "2026-12-21",
                "--end-date",
                "2026-12-25",
            ]

            main(arguments + ["--output", str(output_path)])

            self.assertEqual(
                json.loads(output_path.read_text(encoding="utf-8"))[
                    "matching_issue_count"
                ],
                1,
            )
            stderr = io.StringIO()
            with redirect_stderr(stderr):
                with self.assertRaises(SystemExit) as error:
                    main(arguments + ["--output", str(input_path)])

            self.assertEqual(error.exception.code, 2)
            self.assertIn("output path must not be the input file", stderr.getvalue())
            self.assertEqual(input_path.read_bytes(), original_input)


if __name__ == "__main__":
    unittest.main()
