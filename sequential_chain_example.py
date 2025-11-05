import os
from langchain import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import SimpleSequentialChain

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def create_simple_sequential_chain():
    """
    Create a simple sequential chain for two-step generation.
    Step 1: Generate a story title
    Step 2: Generate the story content
    """
    llm = OpenAI(temperature=0.7)
    
    title_prompt = PromptTemplate(
        input_variables=["genre"],
        template="Generate a creative title for a {genre} story."
    )
    
    title_chain = LLMChain(llm=llm, prompt=title_prompt, output_key="title")
    
    story_prompt = PromptTemplate(
        input_variables=["title"],
        template="Write a short story based on this title: {title}"
    )
    
    story_chain = LLMChain(llm=llm, prompt=story_prompt, output_key="story")
    
    sequential_chain = SimpleSequentialChain(
        chains=[title_chain, story_chain],
        verbose=True
    )
    
    return sequential_chain


def create_recipe_chain():
    """
    Create a sequential chain for recipe generation.
    Step 1: Generate a dish name
    Step 2: Generate ingredients
    Step 3: Generate cooking instructions
    """
    llm = OpenAI(temperature=0.7)
    
    dish_prompt = PromptTemplate(
        input_variables=["cuisine"],
        template="Suggest a traditional dish name from {cuisine} cuisine."
    )
    
    dish_chain = LLMChain(llm=llm, prompt=dish_prompt, output_key="dish")
    
    ingredients_prompt = PromptTemplate(
        input_variables=["dish"],
        template="List ingredients needed for {dish}. Return as comma-separated list."
    )
    
    ingredients_chain = LLMChain(llm=llm, prompt=ingredients_prompt, output_key="ingredients")
    
    instructions_prompt = PromptTemplate(
        input_variables=["dish", "ingredients"],
        template="Provide cooking instructions for {dish} with these ingredients: {ingredients}"
    )
    
    instructions_chain = LLMChain(llm=llm, prompt=instructions_prompt, output_key="instructions")
    
    return dish_chain, ingredients_chain, instructions_chain


if __name__ == "__main__":
    print("Testing Simple Sequential Chain")
    print("=" * 50)
    
    chain = create_simple_sequential_chain()
    result = chain.run("science fiction")
    print(f"\nResult: {result}")
