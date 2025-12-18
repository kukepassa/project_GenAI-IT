# chains.py
from langchain_classic.chains import SequentialChain, LLMChain
from langchain_classic.agents import initialize_agent, AgentType
from config import llm
from prompts import code_gen_prompt, test_gen_prompt
from tools import lint_code

# LLMChain - простая цепь, которая выполняет один запрос к модели
code_gen_chain = LLMChain(llm=llm, prompt=code_gen_prompt, output_key="code")
test_gen_chain = LLMChain(llm=llm, prompt=test_gen_prompt, output_key="tests")

# Последовательность цепей
overall_chain = SequentialChain(
    chains=[code_gen_chain, test_gen_chain],
    input_variables=["description", "language"],
    output_variables=["code", "tests"],
    verbose=True
)


# Agent with Tools
tools = [lint_code]
agent = initialize_agent(tools, llm, agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION, verbose=True)