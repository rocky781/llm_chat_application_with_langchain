import os
from langchain import OpenAI
from langchain.chains import TransformChain
from langchain.prompts import PromptTemplate

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def clean_text_transform(inputs):
    """
    Transform text by cleaning it.
    """
    text = inputs["text"]
    cleaned = text.replace("\n", " ").strip()
    return {"output_text": cleaned}


def uppercase_transform(inputs):
    """
    Transform text to uppercase.
    """
    text = inputs["text"]
    return {"output_text": text.upper()}


def create_transform_chain():
    """
    Create a transform chain.
    """
    transform_chain = TransformChain(
        transform=clean_text_transform,
        input_variables=["text"],
        output_variables=["output_text"]
    )
    return transform_chain


def run_transform_chain():
    """
    Run the transform chain.
    """
    chain = create_transform_chain()
    result = chain.run(text="  Hello\nWorld  ")
    return result


if __name__ == "__main__":
    print("Testing Transform Chain")
    print("=" * 50)
    
    result = run_transform_chain()
    print(f"Original: '  Hello\\nWorld  '")
    print(f"Transformed: '{result['output_text']}'")
