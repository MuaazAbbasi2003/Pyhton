import sys

from automation import (
    calculate_summary,
    print_report,
    print_summary,
    setup_logging,
    validate_tools,
)
from automation.cli import parse_arguments
from automation.exporter import export_report


def main() -> int:
    args = parse_arguments()
    setup_logging(verbose=args.verbose)

    results = validate_tools(tools=args.tools,timeout=args.timeout)
    print_report(results)

    summary = calculate_summary(results)
    print_summary(summary)
    if args.output is not None:
        try:
            export_report(
                results=results,
                summary=summary,
                filename=args.output,
            )
        except OSError:
            return 1
    if summary["total"] == 0:
        print("No validation checks were run.")
        return 1

    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())