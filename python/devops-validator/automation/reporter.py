from .models import CommandResult, SummaryResult


def print_report(results: dict[str, CommandResult]) -> None:
    print("DEVOPS ENVIRONMENT VALIDATOR")
    for name, value in results.items():
        if value["success"]:
            print(f"PASS[{name}]")
            version = value["output"] or value["error"] or "Unavailable"
            print(f"Version: {version}")
        else:
            print(f"FAIL[{name}]")
            print(f"REASON: {value['error']}")

def calculate_summary(results: dict[str, CommandResult]) -> SummaryResult:
    total=len(results)
    passed = sum([value["success"] for value in results.values()])

    if total == 0:
        success_rate = 0.0
    else:
        success_rate = (passed / total) * 100

    return {
        "total":total,
        "passed":passed,
        "failed":total - passed,
        "success_rate":success_rate
    }

def print_summary(summary: SummaryResult) -> None:
    print("\nSUMMARY")
    print(f"total: {summary['total']}")
    print(f"passed: {summary['passed']}")
    print(f"failed: {summary['failed']}")
    print(f"success Rate: {summary['success_rate']:.2f}%")