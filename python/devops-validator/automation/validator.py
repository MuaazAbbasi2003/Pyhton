import sys

from .executor import run_command
from .models import CommandResult

TOOLS: dict[str, list[str]] = {
    "python": [sys.executable, "--version"],
    "git": ["git", "--version"],
    "docker": ["docker", "--version"],
    "terraform": ["terraform", "version"],
    "kubectl": ["kubectl", "version", "--client"],
    "aws": ["aws", "--version"],
}

def validate_tools(
    tools: list[str] | None = None,
    timeout: float = 10.0,
) -> dict[str, CommandResult]:
    results: dict[str, CommandResult] = {}

    selected = list(TOOLS.keys()) if tools is None else tools

    for key in selected:
        if key not in TOOLS:
            raise ValueError(f"Unknown tool: {key!r}. Available: {list(TOOLS)}")
        results[key] = run_command(TOOLS[key], timeout=timeout)

    return results
