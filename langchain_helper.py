import os
from langchain import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SimpleSequentialChain, SequentialChain
from langchain.agents import initialize_agent, Tool
from langchain.agents import AgentType
from langchain.tools import WikipediaQueryRun, WikipediaAPIWrapper
from langchain.tools import LLMMathChain

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


llm = OpenAI(temperature=0.7)


def generate_restaurant_name(cuisine):
    """
    Generate a fancy restaurant name based on cuisine type.
    
    Args:
        cuisine: Type of cuisine (e.g., Indian, Mexican, Italian)
        
    Returns:
        A fancy restaurant name
    """
    prompt_template = PromptTemplate(
        input_variables=["cuisine"],
        template="I want to open a restaurant for {cuisine} food. Suggest me a fancy name for this. Return only one name please."
    )
    
    name_chain = LLMChain(llm=llm, prompt=prompt_template, output_key="restaurant_name")
    
    response = name_chain.run(cuisine)
    return response.strip()


def generate_menu_items(restaurant_name):
    """
    Generate menu items for a restaurant based on its name.
    
    Args:
        restaurant_name: The name of the restaurant
        
    Returns:
        Comma-separated list of menu items
    """
    prompt_template = PromptTemplate(
        input_variables=["restaurant_name"],
        template="Suggest me some food menu items for {restaurant_name}. Return them as a comma-separated list."
    )
    
    menu_chain = LLMChain(llm=llm, prompt=prompt_template, output_key="menu_items")
    
    response = menu_chain.run(restaurant_name)
    return response.strip()


def generate_restaurant_name_and_menu(cuisine):
    """
    Generate both restaurant name and menu items using sequential chain.
    
    Args:
        cuisine: Type of cuisine
        
    Returns:
        Dictionary with restaurant_name and menu_items
    """
    name_template = PromptTemplate(
        input_variables=["cuisine"],
        template="I want to open a restaurant for {cuisine} food. Suggest me a fancy name for this. Return only one name please."
    )
    
    name_chain = LLMChain(llm=llm, prompt=name_template, output_key="restaurant_name")
    
    menu_template = PromptTemplate(
        input_variables=["restaurant_name"],
        template="Suggest me some food menu items for {restaurant_name}. Return them as a comma-separated list."
    )
    
    menu_chain = LLMChain(llm=llm, prompt=menu_template, output_key="menu_items")
    
    sequential_chain = SequentialChain(
        chains=[name_chain, menu_chain],
        input_variables=["cuisine"],
        output_variables=["restaurant_name", "menu_items"]
    )
    
    response = sequential_chain.run(cuisine)
    return response


def create_agent_with_wikipedia():
    """
    Create an agent that can use Wikipedia tool for answering questions.
    
    Returns:
        Configured agent with Wikipedia tool
    """
    wikipedia_tool = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
    llm_math = LLMMathChain(llm=llm)
    
    tools = [
        Tool(
            name="Wikipedia",
            func=wikipedia_tool.run,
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


if __name__ == "__main__":
    print("Testing Restaurant Name Generator")
    print("=" * 50)
    
    result = generate_restaurant_name_and_menu("Italian")
    print(f"Restaurant Name: {result['restaurant_name']}")
    print(f"Menu Items: {result['menu_items']}")
