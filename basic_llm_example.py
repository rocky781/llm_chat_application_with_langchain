import os
from langchain import OpenAI

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


llm = OpenAI(temperature=0.7)


def generate_restaurant_name(cuisine):
    """
    Generate a restaurant name for a given cuisine.
    """
    prompt = f"I want to open a restaurant for {cuisine} food. Suggest me a fancy name for this."
    return llm(prompt).strip()


def generate_recipe(dish_name):
    """
    Generate a recipe for a given dish.
    """
    prompt = f"Provide a simple recipe for {dish_name}."
    return llm(prompt).strip()


def translate_text(text, target_language):
    """
    Translate text to target language.
    """
    prompt = f"Translate the following to {target_language}: {text}"
    return llm(prompt).strip()


def summarize_text(text):
    """
    Summarize the given text.
    """
    prompt = f"Summarize the following: {text}"
    return llm(prompt).strip()


if __name__ == "__main__":
    print("Testing Basic LLM Usage")
    print("=" * 50)
    
    name = generate_restaurant_name("Italian")
    print(f"Restaurant Name: {name}")
    print("-" * 50)
    
    recipe = generate_recipe("Pasta Carbonara")
    print(f"Recipe: {recipe}")
    print("-" * 50)
    
    translated = translate_text("Hello, how are you?", "Spanish")
    print(f"Translated: {translated}")
