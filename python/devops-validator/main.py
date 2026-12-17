import sys

from automation import (
    calculate_summary,
    print_report,
    print_summary,
    validate_tools,
)


def main() -> int:
    results = validate_tools()
    print_report(results)

    summary = calculate_summary(results)
    print_summary(summary)

    if summary["total"] == 0:
        print("No validation checks were run.")
        return 1

    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())