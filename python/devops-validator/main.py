import sys

from automation import run_command


def main():
    result = run_command(["nonexistent_devops_tool_12345", "--version"])
    print("Standard ReturnCode:"f"{result.returncode}")
    print("Standard output:"f"{result.stdout.strip()}")
    print("Standard  Error:"f"{result.stderr.strip()}")
    return  result.returncode

if __name__ == "__main__":
    sys.exit(main())