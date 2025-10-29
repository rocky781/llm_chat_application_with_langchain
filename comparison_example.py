import os
from langchain import OpenAI

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


llm = OpenAI(temperature=0)


def simple_comparison():
    """
    Simple comparison without chain.
    """
    prompt = "Compare Python and JavaScript in 2 sentences."
    return llm(prompt).strip()


def chain_comparison():
    """
    Comparison using chains with multiple steps.
    """
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    
    prompt = PromptTemplate(
        template="List the key features of {language}",
        input_variables=["language"]
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    
    python_features = chain.run(language="Python")
    js_features = chain.run(language="JavaScript")
    
    comparison_prompt = PromptTemplate(
        template="Compare these {python} and {js}",
        input_variables=["python", "js"]
    )
    
    comparison_chain = LLMChain(llm=llm, prompt=comparison_prompt)
    return comparison_chain.run(python=python_features, js=js_features)


if __name__ == "__main__":
    print("Testing Comparisons")
    print("=" * 50)
    
    print("Simple Comparison:")
    print(simple_comparison())
    print("-" * 50)
    
    print("Chain Comparison:")
    print(chain_comparison())
