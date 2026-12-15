import sys

from automation import run_command, validate_tool


def main():
    value1=validate_tool()
    print(value1)

    all_vals = [value["success"] for value in value1.values()]
    return 0 if all(all_vals) else 1


if __name__ == "__main__":
    sys.exit(main())