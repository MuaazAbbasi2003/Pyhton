import unittest
import argparse
from unittest.mock import patch, MagicMock

from main import main
from automation.models import CommandResult


class TestMain(unittest.TestCase):

    def setUp(self) -> None:
        self.success_result: CommandResult = {
            "success": True,
            "output": "Version 1.0",
            "error": "",
            "returncode": 0,
        }

        self.failed_result: CommandResult = {
            "success": False,
            "output": "",
            "error": "Command not found",
            "returncode": None,
        }

        self.args = argparse.Namespace(
            timeout=10.0,
            verbose=False,
            tools=None,
            output=None,
        )

        self.parse_mock = self.start_patch("main.parse_arguments")
        self.logging_mock = self.start_patch("main.setup_logging")
        self.validator_mock = self.start_patch("main.validate_tools")
        self.export_mock = self.start_patch("main.export_report")

        self.start_patch("builtins.print")

        self.parse_mock.return_value = self.args

    def start_patch(self, target: str) -> MagicMock:
        patcher = patch(target)
        mock = patcher.start()
        self.addCleanup(patcher.stop)
        return mock

    def test_all_tools_pass(self) -> None:
        self.validator_mock.return_value = {
            "git": self.success_result,
        }

        self.assertEqual(main(), 0)
        self.export_mock.assert_not_called()

    def test_tool_failure(self) -> None:
        self.validator_mock.return_value = {
            "docker": self.failed_result,
        }

        self.assertEqual(main(), 1)

    def test_no_tools_validated(self) -> None:
        self.validator_mock.return_value = {}

        self.assertEqual(main(), 1)

    def test_argument_forwarding(self) -> None:
        self.args.tools = ["git"]
        self.args.timeout = 5.0
        self.args.verbose = True

        self.validator_mock.return_value = {
            "git": self.success_result,
        }

        main()

        self.logging_mock.assert_called_once_with(verbose=True)

        self.validator_mock.assert_called_once_with(
            tools=["git"],
            timeout=5.0,
        )

    def test_report_export(self) -> None:
        self.args.output = "report.json"

        results = {"git": self.success_result}
        self.validator_mock.return_value = results

        self.assertEqual(main(), 0)

        self.export_mock.assert_called_once_with(
            results=results,
            summary={
                "total": 1,
                "passed": 1,
                "failed": 0,
                "success_rate": 100.0,
            },
            filename="report.json",
        )

    def test_export_when_tool_fails(self) -> None:
        self.args.output = "report.json"

        self.validator_mock.return_value = {
            "docker": self.failed_result,
        }

        self.assertEqual(main(), 1)
        self.export_mock.assert_called_once()

    def test_export_failure(self) -> None:
        self.args.output = "report.json"

        self.validator_mock.return_value = {
            "git": self.success_result,
        }

        self.export_mock.side_effect = OSError("Permission denied")

        self.assertEqual(main(), 1)


if __name__ == "__main__":
    unittest.main()