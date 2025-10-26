import os
from langchain.agents import load_tools
from langchain.agents import initialize_agent
from langchain.agents import AgentType
from langchain import OpenAI

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def create_agent_with_math_tool():
    """
    Create agent with math tool.
    """
    llm = OpenAI(temperature=0)
    tools = load_tools(["llm-math"], llm=llm)
    
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )
    
    return agent


def create_agent_with_search():
    """
    Create agent with search tool.
    """
    os.environ["SERPAPI_API_KEY"] = "your_serpapi_key_here"
    
    llm = OpenAI(temperature=0)
    tools = load_tools(["serpapi"], llm=llm)
    
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )
    
    return agent


def ask_math_question(question):
    """
    Ask a math question to the agent.
    """
    agent = create_agent_with_math_tool()
    return agent.run(question)


if __name__ == "__main__":
    print("Testing Agent with Tools")
    print("=" * 50)
    
    result = ask_math_question("What is 123 * 456?")
    print(f"Result: {result}")
