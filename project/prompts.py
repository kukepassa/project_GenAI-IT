# prompts.py
from langchain_core.prompts import PromptTemplate

# Prompt Templates
code_gen_prompt = PromptTemplate(
    input_variables=["description", "language"],
    template="You are a programmer with many years of experience. Create a full, working code in {language} based on the following description: {description}. Include comments in the code. Ensure the code follows best practices, is efficient, readable, and error-free. Provide only the code, no additional explanations."
)

test_gen_prompt = PromptTemplate(
    input_variables=["code", "language"],
    template="You are a programmer with many years of experience. Write unit tests for the following code in {language}: {code}. Use an appropriate testing framework for {language} (e.g., pytest for Python, JUnit for Java). Provide only the test code."
)