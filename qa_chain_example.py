import os
from langchain import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def simple_qa_chain():
    """
    Simple Q&A chain with no context.
    """
    prompt = PromptTemplate(
        template="Question: {question}\nAnswer:",
        input_variables=["question"]
    )
    
    llm = OpenAI(temperature=0)
    return LLMChain(llm=llm, prompt=prompt)


def contextual_qa_chain():
    """
    Q&A chain with context provided.
    """
    context = """
    Python is a high-level programming language known for its simplicity and readability.
    It supports multiple programming paradigms including procedural, object-oriented, 
    and functional programming. Python is widely used in web development, data science,
    machine learning, and automation.
    """
    
    prompt = PromptTemplate(
        template=f"Context: {context}\n\nQuestion: {{question}}\nAnswer:",
        input_variables=["question"]
    )
    
    llm = OpenAI(temperature=0)
    return LLMChain(llm=llm, prompt=prompt)


if __name__ == "__main__":
    print("Testing Q&A Chains")
    print("=" * 50)
    
    chain = simple_qa_chain()
    result = chain.run(question="What is Python?")
    print(f"Simple QA: {result}")
    print("-" * 50)
    
    chain = contextual_qa_chain()
    result = chain.run(question="What programming paradigms does Python support?")
    print(f"Contextual QA: {result}")
