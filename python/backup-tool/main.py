import argparse
import sys
from backup import create_backup


def main():

    parser = argparse.ArgumentParser(
        description="Python Backup Automation Tool"
    )

    parser.add_argument(
        "--source",
        required=True
    )

    parser.add_argument(
        "--destination",
        required=True
    )

    parser.add_argument(
        "--dry-run",
        action="store_true"
    )

    args = parser.parse_args()

    try:

        result = create_backup(
            args.source,
            args.destination,
            args.dry_run
        )

        print(result)

        return 0

    except (OSError, ValueError) as error:

        print(
            f"Backup failed: {error}",
            file=sys.stderr
        )

        return 1


if __name__ == "__main__":
    sys.exit(main())