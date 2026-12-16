def print_report(results):
    print("DEVOPS ENVIRONMENT VALIDATOR")
    for name, value in results.items():
        if value["success"]:
            print(f"PASS[{name}]")
            version = value["output"] or value["error"] or "Unavailable"
            print(f"Version: {version}")
        else:
            print(f"FAIL[{name}]")
            print(f"REASON: {value['error']}")

def calculate_summary(results):
    total=len(results)
    passed = sum([value["success"] for value in results.values()])

    if total == 0:
        success_rate = 0.0
    else:
        success_rate = (passed / total) * 100

    return {
        "Total":total,
        "Passed":passed,
        "Failed":total - passed,
        "Success Rate":success_rate
    }

def print_summary(summary):
    print("\nSUMMARY")
    print(f"Total: {summary['Total']}")
    print(f"Passed: {summary['Passed']}")
    print(f"Failed: {summary['Failed']}")
    print(f"Success Rate: {summary['Success Rate']:.2f}%")