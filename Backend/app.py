from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os

from test_generator import generate_tests
from validator import validate_tests
from report import generate_report

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

SUPPORTED_LANGUAGES = {
    ".py": "python",
    ".cs": "csharp",
    ".js": "javascript",
    ".ts": "typescript"
}

@app.post("/generate-tests")
async def generate_tests_api(
    file: UploadFile = File(...),
    language: str | None = None
):
    try:
        code = (await file.read()).decode("utf-8")

        ext = os.path.splitext(file.filename)[1]

        if language is None:
            language = SUPPORTED_LANGUAGES.get(ext)

        if language not in SUPPORTED_LANGUAGES.values():
            raise HTTPException(status_code=400, detail="Unsupported language")

        tests = generate_tests(code, language)
        validation = validate_tests(tests)
        report = generate_report(validation)

        return {
            "language": language,
            "generated_tests": tests,
            "validation": validation,
            "report": report
        }

    except Exception as e:
        print("🔥 ERROR:", str(e))   
        raise HTTPException(status_code=500, detail=str(e))

