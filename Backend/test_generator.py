from llm import llm

LANGUAGE_FRAMEWORKS = {
    "python": "pytest",
    "csharp": "xUnit or NUnit",
    "javascript": "Jest",
    "typescript": "Jest with TypeScript"
}

def generate_tests(code: str, language: str):
    framework = LANGUAGE_FRAMEWORKS[language]

    prompt = f"""
    You are a senior QA engineer.

    Generate unit test cases using {framework} for the following {language} code.

    Include:
    - Positive test cases
    - Negative test cases
    - Edge cases
    - Mocking where applicable

    Return ONLY test code.

    Source Code:
    {code}
    """
    return llm.invoke(prompt)
