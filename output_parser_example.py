import os
from langchain import OpenAI
from langchain.output_parsers import CommaSeparatedListOutputParser
from langchain.prompts import PromptTemplate

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def parse_comma_separated_list():
    """
    Parse output as comma-separated list.
    """
    output_parser = CommaSeparatedListOutputParser()
    
    prompt = PromptTemplate(
        template="List 5 {topic}",
        input_variables=["topic"],
        output_parser=output_parser
    )
    
    llm = OpenAI(temperature=0)
    chain = prompt | llm | output_parser
    
    return chain.run(topic="programming languages")


def parse_json_format():
    """
    Parse output as JSON format.
    """
    from langchain.output_parsers import JSONOutputParser
    from langchain.pydantic_v1 import BaseModel
    
    class Joke(BaseModel):
        setup: str
        punchline: str
    
    output_parser = JSONOutputParser(pydantic_object=Joke)
    
    prompt = PromptTemplate(
        template="Tell me a joke about {topic}",
        input_variables=["topic"],
        output_parser=output_parser
    )
    
    llm = OpenAI(temperature=0.7)
    chain = prompt | llm | output_parser
    
    return chain.run(topic="cats")


def parse_structured_output():
    """
    Parse output as structured format.
    """
    from langchain.output_parsers import StructuredOutputParser, ResponseSchema
    
    response_schemas = [
        ResponseSchema(name="name", description="The name of the person"),
        ResponseSchema(name="age", description="The age of the person"),
        ResponseSchema(name="occupation", description="The occupation of the person")
    ]
    
    output_parser = StructuredOutputParser.from_response_schemas(response_schemas)
    
    prompt = PromptTemplate(
        template="Describe a person who is a {profession}",
        input_variables=["profession"],
        output_parser=output_parser
    )
    
    llm = OpenAI(temperature=0.7)
    chain = prompt | llm | output_parser
    
    return chain.run(profession="software engineer")


if __name__ == "__main__":
    print("Testing Output Parsers")
    print("=" * 50)
    
    print("Comma-Separated List:")
    result = parse_comma_separated_list()
    print(result)
    print("-" * 50)
    
    print("JSON Format:")
    result = parse_json_format()
    print(result)
    print("-" * 50)
    
    print("Structured Output:")
    result = parse_structured_output()
    print(result)
