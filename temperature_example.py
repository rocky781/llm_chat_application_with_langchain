import os
from langchain import OpenAI

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def test_temperature_zero():
    """
    Test LLM with temperature 0 for deterministic output.
    """
    llm = OpenAI(temperature=0)
    prompt = "What is the capital of France?"
    return llm(prompt).strip()


def test_temperature_low():
    """
    Test LLM with low temperature for focused output.
    """
    llm = OpenAI(temperature=0.3)
    prompt = "Give me a short motivational quote."
    return llm(prompt).strip()


def test_temperature_medium():
    """
    Test LLM with medium temperature for balanced output.
    """
    llm = OpenAI(temperature=0.7)
    prompt = "Suggest a creative business name for an AI company."
    return llm(prompt).strip()


def test_temperature_high():
    """
    Test LLM with high temperature for creative output.
    """
    llm = OpenAI(temperature=1.0)
    prompt = "Write a funny one-line joke."
    return llm(prompt).strip()


if __name__ == "__main__":
    print("Testing Different Temperature Values")
    print("=" * 50)
    
    print("Temperature 0 (Deterministic):")
    print(test_temperature_zero())
    print("-" * 50)
    
    print("Temperature 0.3 (Focused):")
    print(test_temperature_low())
    print("-" * 50)
    
    print("Temperature 0.7 (Balanced):")
    print(test_temperature_medium())
    print("-" * 50)
    
    print("Temperature 1.0 (Creative):")
    print(test_temperature_high())
