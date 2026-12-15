import sys

from .executer import run_command

TOOLS = {
    "Python":     [sys.executable, "--version"],
    "Git":        ["git", "--version"],
    "Docker":     ["docker", "--version"],
    "Terraform":  ["terraform", "version"],
    "Kubectl":    ["kubectl", "version", "--client"],
    "AWS CLI":    ["aws", "--version"],
}

def validate_tool():
    results= {}

    for key, value in TOOLS.items():
        result= run_command(value)
        results[key]=result
    return results
