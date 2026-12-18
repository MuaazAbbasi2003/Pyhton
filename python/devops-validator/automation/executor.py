import subprocess

from .models import CommandResult
from .result_builder import build_command_result

import logging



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
    logger = logging.getLogger(__name__)
    logger.debug("Executing command: %s", command)
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if result.returncode == 0:
            logger.debug("Command completed successfully: %s", command)
        else:
            logger.warning(
                "Command failed: %s (rc=%s)",
                command,
                result.returncode,
            )
        return build_command_result(
            success=result.returncode == 0,
            output=result.stdout.strip(),
            returncode=result.returncode,
            error=result.stderr.strip(),
        )
    except subprocess.TimeoutExpired as e:
        logger.warning("Command timed out after %ss: %s", timeout, command)
        return build_command_result(
            success=False, output="", returncode=None, error=f"Timer ran out {e}"
        )
    except FileNotFoundError as e:
        logger.warning("Command not found: %s (%s)", command, e)
        return build_command_result(
            success=False, output="", returncode=None, error=f"Command not found: {e}"
        )
    except OSError as e:
        logger.error("OS error running %s: %s", command, e)
        return build_command_result(
            success=False, output="", returncode=None, error=str(e)
        )