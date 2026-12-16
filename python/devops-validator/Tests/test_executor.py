import subprocess
import unittest
from unittest.mock import patch, Mock

from automation import run_command


class TestRunCommand(unittest.TestCase):
    @patch("automation.executer.subprocess.run")
    def test_run_command_success(self, mock_subprocess_run):
        fake_result = Mock()
        fake_result.returncode = 0
        fake_result.stdout = "Docker version 27.0.0, build abc123\n"
        fake_result.stderr = ""
        mock_subprocess_run.return_value = fake_result

        result = run_command(["docker", "--version"])

        mock_subprocess_run.assert_called_once_with(
            ["docker", "--version"],
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertTrue(result["success"])
        self.assertEqual(result["returncode"], 0)
        self.assertEqual(result["output"], "Docker version 27.0.0, build abc123")
        self.assertEqual(result["error"], "")

    @patch("automation.executer.subprocess.run")
    def test_failed_command(self, mock_subprocess_run):
        fake_result = Mock()
        fake_result.returncode = 1
        fake_result.stdout = ""
        fake_result.stderr = "docker: unknown flag: --bad\n"
        mock_subprocess_run.return_value = fake_result

        result = run_command(["docker", "--bad"])

        self.assertFalse(result["success"])
        self.assertEqual(result["returncode"], 1)
        self.assertEqual(result["output"], "")
        self.assertEqual(result["error"], "docker: unknown flag: --bad")

    @patch("automation.executer.subprocess.run")
    def test_missing_executable(self, mock_subprocess_run):
        mock_subprocess_run.side_effect = FileNotFoundError(
            "No such file or directory: 'docker'"
        )

        result = run_command(["docker", "--version"])

        self.assertFalse(result["success"])
        self.assertIsNone(result["returncode"])   # or adjust to your implementation
        self.assertEqual(result["output"], "")
        self.assertIn("No such file or directory", result["error"])

    @patch("automation.executer.subprocess.run")
    def test_timeout(self, mock_subprocess_run):
        mock_subprocess_run.side_effect = subprocess.TimeoutExpired(
            cmd=["docker", "--version"], timeout=10
        )

        result = run_command(["docker", "--version"])

        self.assertFalse(result["success"])
        self.assertIsNone(result["returncode"])   # or adjust to your implementation
        self.assertEqual(result["output"], "")
        self.assertIn("timed out", result["error"].lower())

    @patch("automation.executer.subprocess.run")
    def test_os_error(self, mock_subprocess_run):
        mock_subprocess_run.side_effect = OSError("Permission denied")

        result = run_command(["docker", "--version"])

        self.assertFalse(result["success"])
        self.assertIsNone(result["returncode"])   # or adjust to your implementation
        self.assertEqual(result["output"], "")
        self.assertIn("Permission denied", result["error"])

    @patch("automation.executer.subprocess.run")
    def test_custom_timeout(self, mock_subprocess_run):
        # Verify a custom timeout argument is passed through to subprocess.run
        fake_result = Mock()
        fake_result.returncode = 0
        fake_result.stdout = "ok\n"
        fake_result.stderr = ""
        mock_subprocess_run.return_value = fake_result

        result = run_command(["echo", "ok"], timeout=30)

        mock_subprocess_run.assert_called_once_with(
            ["echo", "ok"],
            check=False,
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertTrue(result["success"])
        self.assertEqual(result["returncode"], 0)
        self.assertEqual(result["output"], "ok")
        self.assertEqual(result["error"], "")


if __name__ == "__main__":
    unittest.main()