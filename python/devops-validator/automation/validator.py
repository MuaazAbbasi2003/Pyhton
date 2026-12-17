import sys

from .executor import run_command
from .models import CommandResult

TOOLS: dict[str, list[str]] = {
    "Python":     [sys.executable, "--version"],
    "Git":        ["git", "--version"],
    "Docker":     ["docker", "--version"],
    "Terraform":  ["terraform", "version"],
    "Kubectl":    ["kubectl", "version", "--client"],
    "AWS CLI":    ["aws", "--version"],
}

def validate_tools()->dict[str, CommandResult]:
    results= {}

    for key, value in TOOLS.items():
        result= run_command(value)
        results[key]=result
    return results
