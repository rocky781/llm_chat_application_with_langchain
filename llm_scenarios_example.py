import os
from langchain import OpenAI

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"

llm = OpenAI(temperature=0.7)


def test_qa_scenario():
    """
    Test question answering scenario.
    """
    prompt = "What is the capital of Japan?"
    return llm(prompt).strip()


def test_code_generation():
    """
    Test code generation scenario.
    """
    prompt = "Write a Python function to check if a number is prime."
    return llm(prompt).strip()


def test_creative_writing():
    """
    Test creative writing scenario.
    """
    prompt = "Write a haiku about artificial intelligence."
    return llm(prompt).strip()


def test_explanation():
    """
    Test explanation scenario.
    """
    prompt = "Explain what is machine learning in simple terms to a 5-year-old."
    return llm(prompt).strip()


def test_analysis():
    """
    Test analysis scenario.
    """
    prompt = "Analyze the pros and cons of remote work."
    return llm(prompt).strip()


def test_comparison():
    """
    Test comparison scenario.
    """
    prompt = "Compare Python and JavaScript programming languages."
    return llm(prompt).strip()


if __name__ == "__main__":
    print("Testing Various LLM Scenarios")
    print("=" * 50)
    
    print("Question Answering:")
    print(test_qa_scenario())
    print("-" * 50)
    
    print("Code Generation:")
    print(test_code_generation())
    print("-" * 50)
    
    print("Creative Writing:")
    print(test_creative_writing())
