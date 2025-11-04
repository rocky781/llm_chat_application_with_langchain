import os
from langchain import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import RouterChain, LLMChain

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def create_router_chain():
    """
    Create a router chain that selects between different chains.
    """
    llm = OpenAI(temperature=0)
    
    physics_template = """You are a physics professor. Answer this physics question: {input}"""
    math_template = """You are a math professor. Answer this math question: {input}"""
    
    physics_prompt = PromptTemplate(template=physics_template, input_variables=["input"])
    math_prompt = PromptTemplate(template=math_template, input_variables=["input"])
    
    physics_chain = LLMChain(llm=llm, prompt=physics_prompt)
    math_chain = LLMChain(llm=llm, prompt=math_prompt)
    
    destination_chains = {
        "physics": physics_chain,
        "math": math_chain
    }
    
    default_chain = LLMChain(llm=llm, prompt=PromptTemplate(template="{input}", input_variables=["input"]))
    
    router_chain = RouterChain(
        default_chain=default_chain,
        destination_chains=destination_chains,
        router_prompt=PromptTemplate(
            template="Given the input: {input}, classify it as physics or math. Return only 'physics' or 'math'.",
            input_variables=["input"]
        ),
        router_llm=llm
    )
    
    return router_chain


def route_question(question):
    """
    Route a question to the appropriate chain.
    """
    chain = create_router_chain()
    return chain.run(question)


if __name__ == "__main__":
    print("Testing Router Chain")
    print("=" * 50)
    
    result = route_question("What is quantum entanglement?")
    print(f"Physics Question: {result}")
    print("-" * 50)
    
    result = route_question("What is the derivative of x^2?")
    print(f"Math Question: {result}")
