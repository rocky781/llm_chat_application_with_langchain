import os
from langchain import OpenAI
from langchain.agents import initialize_agent, Tool, AgentType
from langchain.tools import WikipediaQueryRun, WikipediaAPIWrapper
from langchain.tools import LLMMathChain

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def create_wikipedia_agent():
    """
    Create an agent with Wikipedia tool for answering questions.
    
    Returns:
        Configured agent with Wikipedia tool
    """
    llm = OpenAI(temperature=0)
    
    wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
    llm_math = LLMMathChain(llm=llm)
    
    tools = [
        Tool(
            name="Wikipedia",
            func=wikipedia.run,
            description="Useful for answering questions about people, places, and historical events"
        ),
        Tool(
            name="Calculator",
            func=llm_math.run,
            description="Useful for performing mathematical calculations"
        )
    ]
    
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )
    
    return agent


def ask_agent(question):
    """
    Ask a question to the agent.
    
    Args:
        question: The question to ask
        
    Returns:
        Agent's response
    """
    agent = create_wikipedia_agent()
    return agent.run(question)


if __name__ == "__main__":
    print("Testing Agent with Wikipedia Tool")
    print("=" * 50)
    
    question = "When was Elon Musk born and what is his age in 2023?"
    print(f"Question: {question}")
    print("-" * 50)
    
    result = ask_agent(question)
    print(f"\nAnswer: {result}")
