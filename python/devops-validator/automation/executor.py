import subprocess

from .models import CommandResult
from .result_builder import build_command_result


def run_command(command: list[str], timeout: float | None = 10) -> CommandResult:
    """Execute an external command and capture its result.

Runs a command as a subprocess and returns a standardized
result containing its execution status, output, error
message, and return code.

Args:
    command: Command and arguments as a list of strings.
    timeout: Maximum execution time in seconds.
        Defaults to 10. None disables the timeout.

Returns:
    CommandResult containing the execution outcome.
    The return code is None if the command cannot be
    started or does not complete before the timeout.

Note:
    TimeoutExpired, FileNotFoundError, and OSError
    exceptions are handled and reported through the
    returned result.
"""
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return build_command_result(
            success=result.returncode == 0,
            output=result.stdout.strip(),
            returncode=result.returncode,
            error=result.stderr.strip(),
        )
    except subprocess.TimeoutExpired as e:
        return build_command_result(
            success=False, output="", returncode=None, error=f"Timer ran out {e}"
        )
    except FileNotFoundError as e:
        return build_command_result(
            success=False, output="", returncode=None, error=f"Command not found: {e}"
        )
    except OSError as e:
        return build_command_result(
            success=False, output="", returncode=None, error=str(e)
        )