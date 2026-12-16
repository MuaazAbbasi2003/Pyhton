import subprocess

from .handler1 import returnable
from .models import CommandResult

def run_command(command: list[str], timeout: int|float|None = 10) -> CommandResult:
    try:
        result = subprocess.run(command, check=False, capture_output=True, text=True, timeout=timeout)
        return returnable(success=result.returncode == 0, output=result.stdout.strip(), returncode=result.returncode, error=result.stderr.strip())
    except subprocess.TimeoutExpired as e:
        return returnable(
            success=False, output="", returncode=None, error=f"Timer ran out {e}"
        )
    except FileNotFoundError as e:
        return returnable( success=False,output= "",returncode= None, error=f"Command not found: {e}")
    except OSError as e:
        return returnable(
            success=False, output="", returncode=None, error= str(e))




