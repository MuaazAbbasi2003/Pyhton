import argparse
import math


def parse_arguments() -> argparse.Namespace:
    """Parse and validate command-line arguments."""

    parser = argparse.ArgumentParser(
        description="Validate the availability of essential DevOps tools."
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Execution timeout (seconds)",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable detailed logging",
    )

    parser.add_argument(
        "--tools",
        nargs="+",
        type=str,
        choices=["python", "git", "docker", "terraform", "kubectl", "aws"],
        help="Select specific DevOps tools to validate",
    )

    parser.add_argument(
        "--output",
        type=str,
        help="JSON report filename",
        default="reports/report.json",
    )

    args = parser.parse_args()

    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("Timeout must be a positive, finite number.")

    return args


if __name__ == "__main__":
    print(parse_arguments())