def validate_tests(test_code):
    checks = {
    "has_assert": "assert" in test_code.lower(),
    "has_test": "test" in test_code.lower()
    }
    return checks