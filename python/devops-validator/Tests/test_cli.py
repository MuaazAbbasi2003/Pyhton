import unittest
from unittest.mock import patch
from contextlib import redirect_stderr
from io import StringIO

from automation.cli import parse_arguments


class TestCLI(unittest.TestCase):

    def test_default_arguments(self) -> None:
        with patch("sys.argv", ["main.py"]):
            args = parse_arguments()

        self.assertEqual(args.timeout, 10.0)
        self.assertFalse(args.verbose)
        self.assertIsNone(args.tools)
        self.assertIsNone(args.output)

    def test_custom_timeout(self) -> None:
        with patch("sys.argv", ["main.py", "--timeout", "5"]):
            args = parse_arguments()

        self.assertEqual(args.timeout, 5.0)

    def test_verbose_flag(self) -> None:
        with patch("sys.argv", ["main.py", "--verbose"]):
            args = parse_arguments()

        self.assertTrue(args.verbose)

    def test_selected_tools(self) -> None:
        with patch(
            "sys.argv",
            ["main.py", "--tools", "python", "git"],
        ):
            args = parse_arguments()

        self.assertEqual(args.tools, ["python", "git"])

    def test_output_filename(self) -> None:
        with patch(
            "sys.argv",
            ["main.py", "--output", "report.json"],
        ):
            args = parse_arguments()

        self.assertEqual(args.output, "report.json")

    def test_invalid_tool(self) -> None:
        with patch(
            "sys.argv",
            ["main.py", "--tools", "invalid_tool"],
        ):
            with redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as context:
                    parse_arguments()

        self.assertEqual(context.exception.code, 2)

    def test_invalid_timeout(self) -> None:
        for value in ["-5", "0", "nan", "inf", "hello"]:
            with self.subTest(timeout=value):
                with patch(
                    "sys.argv",
                    ["main.py", "--timeout", value],
                ):
                    with redirect_stderr(StringIO()):
                        with self.assertRaises(SystemExit) as context:
                            parse_arguments()

                self.assertEqual(context.exception.code, 2)


if __name__ == "__main__":
    unittest.main()