import json
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from automation.exporter import export_report
from automation.models import CommandResult, SummaryResult


class TestExportReport(unittest.TestCase):

    def setUp(self) -> None:
        self.results: dict[str, CommandResult] = {
            "git": {
                "success": True,
                "output": "git version 2.50.1",
                "error": "",
                "returncode": 0,
            }
        }

        self.summary: SummaryResult = {
            "total": 1,
            "passed": 1,
            "failed": 0,
            "success_rate": 100.0,
        }

    def test_report_created(self) -> None:
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "report.json"

            export_report(self.results, self.summary, str(path))

            self.assertTrue(path.is_file())

    def test_report_content(self) -> None:
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "report.json"

            export_report(self.results, self.summary, str(path))

            data = json.loads(path.read_text(encoding="utf-8"))

            self.assertEqual(
                data["application"],
                "DevOps Environment Validator",
            )
            self.assertEqual(data["summary"], self.summary)
            self.assertEqual(data["results"], self.results)

    def test_nested_directory_creation(self) -> None:
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "reports" / "test" / "report.json"

            self.assertFalse(path.parent.exists())

            export_report(self.results, self.summary, str(path))

            self.assertTrue(path.parent.is_dir())
            self.assertTrue(path.is_file())

    def test_timestamp(self) -> None:
        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "report.json"

            export_report(self.results, self.summary, str(path))

            data = json.loads(path.read_text(encoding="utf-8"))

            timestamp = datetime.fromisoformat(data["timestamp"])

            self.assertIsNotNone(timestamp.tzinfo)
            self.assertEqual(timestamp.utcoffset(), timedelta(0))

    @patch("automation.exporter.Path.write_text")
    def test_export_failure(self, mock_write: MagicMock) -> None:
        mock_write.side_effect = OSError("Permission denied")

        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "report.json"

            with self.assertLogs("automation.exporter", level="ERROR"):
                with self.assertRaisesRegex(OSError, "Permission denied"):
                    export_report(
                        self.results,
                        self.summary,
                        str(path),
                    )

            mock_write.assert_called_once()
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()