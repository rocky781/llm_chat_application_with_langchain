import os
from langchain import OpenAI
from langchain.prompts import PromptTemplate, FewShotPromptTemplate
from langchain.prompts import SemanticSimilarityExampleSelector
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


llm = OpenAI(temperature=0.7)


def create_simple_prompt_template():
    """
    Create a simple prompt template with one variable.
    """
    template = PromptTemplate(
        input_variables=["cuisine"],
        template="I want to open a restaurant for {cuisine} food. Suggest me a fancy name for this."
    )
    
    formatted_prompt = template.format(cuisine="Mexican")
    return formatted_prompt


def create_multi_variable_prompt_template():
    """
    Create a prompt template with multiple variables.
    """
    template = PromptTemplate(
        input_variables=["cuisine", "restaurant_type"],
        template="I want to open a {restaurant_type} restaurant for {cuisine} food. Suggest me a fancy name for this."
    )
    
    formatted_prompt = template.format(cuisine="Italian", restaurant_type="fine dining")
    return formatted_prompt


def create_few_shot_prompt():
    """
    Create a few-shot prompt template with examples.
    """
    examples = [
        {"word": "happy", "antonym": "sad"},
        {"word": "tall", "antonym": "short"},
    ]
    
    example_prompt = PromptTemplate(
        input_variables=["word", "antonym"],
        template="Word: {word}\nAntonym: {antonym}"
    )
    
    few_shot_prompt = FewShotPromptTemplate(
        examples=examples,
        example_prompt=example_prompt,
        prefix="Give the antonym of every input",
        suffix="Word: {input}\nAntonym:",
        input_variables=["input"]
    )
    
    return few_shot_prompt.format(input="big")


if __name__ == "__main__":
    print("Testing Prompt Templates")
    print("=" * 50)
    
    simple_prompt = create_simple_prompt_template()
    print(f"Simple Prompt:\n{simple_prompt}")
    print("-" * 50)
    
    multi_prompt = create_multi_variable_prompt_template()
    print(f"Multi-variable Prompt:\n{multi_prompt}")
    print("-" * 50)
    
    few_shot = create_few_shot_prompt()
    print(f"Few-shot Prompt:\n{few_shot}")
