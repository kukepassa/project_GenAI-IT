# tools.py
import os
import pylint.lint
from langchain_classic.tools import tool

# Custom Tool for Linting
@tool
def lint_code(code: str, language: str = "python") -> str:
    """Run pylint on the given code and return the report. Currently supports Python only; for other languages, returns a placeholder."""
    if language.lower() != "python":
        return "Linting not supported for non-Python languages yet."
    try:
        with open("temp_code.py", "w") as f:
            f.write(code)
        runner = pylint.lint.Run(["temp_code.py"], exit=False)
        report = runner.linter.stats.global_note
        os.remove("temp_code.py")
        return f"Pylint score: {report}/10"
    except Exception as e:
        return f"Error during linting: {str(e)}"