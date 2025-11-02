import os
from langchain import OpenAI

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def test_model_gpt3():
    """
    Test GPT-3.5 model.
    """
    llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0.7)
    return llm("What is artificial intelligence?").strip()


def test_model_text_davinci():
    """
    Test text-davinci model.
    """
    llm = OpenAI(model="text-davinci-003", temperature=0.7)
    return llm("Explain machine learning in simple terms.").strip()


def test_max_tokens():
    """
    Test with max_tokens parameter.
    """
    llm = OpenAI(temperature=0.7, max_tokens=50)
    return llm("Write a short story.").strip()


def test_frequency_penalty():
    """
    Test with frequency_penalty parameter.
    """
    llm = OpenAI(temperature=0.7, frequency_penalty=0.5)
    return llm("Describe a beautiful sunset.").strip()


def test_presence_penalty():
    """
    Test with presence_penalty parameter.
    """
    llm = OpenAI(temperature=0.7, presence_penalty=0.5)
    return llm("Talk about technology.").strip()


if __name__ == "__main__":
    print("Testing Different Model Parameters")
    print("=" * 50)
    
    print("GPT-3.5 Model:")
    print(test_model_gpt3())
    print("-" * 50)
    
    print("Text-Davinci Model:")
    print(test_model_text_davinci())
    print("-" * 50)
    
    print("Max Tokens (50):")
    print(test_max_tokens())
