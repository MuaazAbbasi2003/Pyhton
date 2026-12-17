from .models import CommandResult

def build_command_result(
    success: bool,
    output: str,
    returncode: int | None,
    error: str,
) -> CommandResult:
    return {
        "success": success ,
        "output": output,
        "error": error,
        "returncode": returncode
    }