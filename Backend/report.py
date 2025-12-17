def generate_report(validation):
    passed = all(validation.values())
    return {
    "status": "PASS" if passed else "FAIL",
    "details": validation
    }