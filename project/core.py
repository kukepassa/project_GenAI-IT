# core.py
import re
from config import logger
from chains import overall_chain, agent


def extract_language(description):
    """Extract programming language from description using simple regex patterns."""
    patterns = {
        "python": r"\b(python|py|питон|пайтон)\b",
        "java": r"\b(java|джав|джава)\b",
        "javascript": r"\b(javascript|js|джаваскрипт)\b",
        # Add more languages as needed
    }
    description_lower = description.lower()
    for lang, pattern in patterns.items():
        if re.search(pattern, description_lower):
            return lang
    return "python"  # Default to Python


def generate_and_check_code(description):
    try:
        if not description.strip():
            raise ValueError("Description cannot be empty.")

        language = extract_language(description)
        logger.info(f"Detected language: {language} for description: {description}")

        chain_result = overall_chain({"description": description, "language": language.capitalize()})
        code = chain_result["code"]
        tests = chain_result["tests"]

        logger.info("Running lint on generated code")
        lint_result = agent.run(input=f"Lint this code in {language}: {code}")

        return {
            "code": code,
            "tests": tests,
            "lint": lint_result,
            "language": language
        }
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        if "API" in str(e):
            return {"error": "API error occurred. Please check your OpenAI API key."}
        return {"error": str(e)}