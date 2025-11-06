"""
Testing utilities for LangChain application.

This module provides utilities for testing the LangChain components.
"""


def test_imports():
    """Test that all imports work."""
    try:
        from langchain import OpenAI
        from langchain.prompts import PromptTemplate
        from langchain.chains import LLMChain
        from langchain.memory import ConversationBufferMemory
        return True
    except ImportError as e:
        return False


def test_api_key():
    """Test if API key is set."""
    import os
    key = os.environ.get("OPENAI_API_KEY", "")
    return key.startswith("sk-")


def test_basic_llm():
    """Test if LLM works."""
    try:
        from langchain import OpenAI
        llm = OpenAI(temperature=0)
        result = llm("Say 'test successful'").strip()
        return "test successful" in result.lower()
    except Exception as e:
        return False


if __name__ == "__main__":
    print("Running Tests")
    print("=" * 50)
    
    print(f"Imports: {'PASS' if test_imports() else 'FAIL'}")
    print(f"API Key: {'PASS' if test_api_key() else 'FAIL'}")
    print(f"LLM Test: {'PASS' if test_basic_llm() else 'FAIL'}")
