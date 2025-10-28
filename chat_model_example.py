import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def create_chat_model():
    """
    Create a chat model instance.
    """
    chat = ChatOpenAI(temperature=0.7)
    return chat


def simple_chat():
    """
    Simple chat interaction.
    """
    chat = create_chat_model()
    messages = [HumanMessage(content="Hello! How are you?")]
    return chat(messages).content


def chat_with_system_message():
    """
    Chat with system message to set context.
    """
    chat = create_chat_model()
    messages = [
        SystemMessage(content="You are a helpful Python programming assistant."),
        HumanMessage(content="How do I create a list in Python?")
    ]
    return chat(messages).content


def multi_turn_conversation():
    """
    Multi-turn conversation with history.
    """
    chat = create_chat_model()
    messages = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content="My name is John."),
        AIMessage(content="Hello John! Nice to meet you."),
        HumanMessage(content="What's my name?")
    ]
    return chat(messages).content


def creative_chat():
    """
    Chat with high temperature for creativity.
    """
    chat = ChatOpenAI(temperature=0.9)
    messages = [HumanMessage(content="Write a short poem about AI.")]
    return chat(messages).content


if __name__ == "__main__":
    print("Testing Chat Models")
    print("=" * 50)
    
    print("Simple Chat:")
    print(simple_chat())
    print("-" * 50)
    
    print("Chat with System Message:")
    print(chat_with_system_message())
    print("-" * 50)
    
    print("Multi-turn Conversation:")
    print(multi_turn_conversation())
    print("-" * 50)
    
    print("Creative Chat:")
    print(creative_chat())
