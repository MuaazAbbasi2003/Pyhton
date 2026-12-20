import unittest
from unittest.mock import patch, MagicMock

from automation.validator import validate_tools, TOOLS
from automation.models import CommandResult


class TestValidateTools(unittest.TestCase):

    def setUp(self) -> None:
        self.fake_result: CommandResult = {
            "success": True,
            "output": "Version 1.0",
            "error": "",
            "returncode": 0,
        }

    @patch("automation.validator.run_command")
    def test_all_tools(self, mock_run: MagicMock) -> None:
        mock_run.return_value = self.fake_result

        results = validate_tools()

        self.assertEqual(set(results), set(TOOLS))
        self.assertEqual(mock_run.call_count, len(TOOLS))

    @patch("automation.validator.run_command")
    def test_selected_tools(self, mock_run: MagicMock) -> None:
        mock_run.return_value = self.fake_result

        results = validate_tools(tools=["python", "git"])

        self.assertEqual(set(results), {"python", "git"})
        self.assertEqual(mock_run.call_count, 2)

    @patch("automation.validator.run_command")
    def test_custom_timeout(self, mock_run: MagicMock) -> None:
        mock_run.return_value = self.fake_result

        validate_tools(tools=["git"], timeout=5.0)

        mock_run.assert_called_once_with(
            TOOLS["git"], timeout=5.0
        )

    @patch("automation.validator.run_command")
    def test_empty_tools(self, mock_run: MagicMock) -> None:
        results = validate_tools(tools=[])

        self.assertEqual(results, {})
        mock_run.assert_not_called()

    @patch("automation.validator.run_command")
    def test_invalid_tool(self, mock_run: MagicMock) -> None:
        with self.assertRaises(ValueError):
            validate_tools(tools=["invalid_tool"])

        mock_run.assert_not_called()


if __name__ == "__main__":
    unittest.main()