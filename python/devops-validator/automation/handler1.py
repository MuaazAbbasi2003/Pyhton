from .models import CommandResult

def returnable(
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