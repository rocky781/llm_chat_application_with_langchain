import os
from langchain import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def create_simple_llm_chain():
    """
    Create a simple LLM chain with prompt template.
    """
    llm = OpenAI(temperature=0.7)
    
    prompt = PromptTemplate(
        input_variables=["topic"],
        template="Explain {topic} in simple terms."
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    
    return chain


def create_translation_chain():
    """
    Create a chain for translation tasks.
    """
    llm = OpenAI(temperature=0.3)
    
    prompt = PromptTemplate(
        input_variables=["text", "language"],
        template="Translate the following to {language}: {text}"
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    
    return chain


def create_summarization_chain():
    """
    Create a chain for text summarization.
    """
    llm = OpenAI(temperature=0.5)
    
    prompt = PromptTemplate(
        input_variables=["text"],
        template="Summarize the following text:\n\n{text}"
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    
    return chain


if __name__ == "__main__":
    print("Testing LLM Chains")
    print("=" * 50)
    
    chain = create_simple_llm_chain()
    result = chain.run("machine learning")
    print(f"Explanation: {result}")
    print("-" * 50)
    
    translation_chain = create_translation_chain()
    result = translation_chain.run(text="Hello world", language="French")
    print(f"Translation: {result}")
