import os
from langchain import OpenAI
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from langchain.memory import ConversationSummaryMemory

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


def create_conversation_with_summary_memory():
    """
    Create conversation with summary memory.
    This is useful for long conversations.
    """
    llm = OpenAI(temperature=0)
    memory = ConversationSummaryMemory(llm=llm)
    
    from langchain.chains import ConversationChain
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=True
    )
    
    return conversation


def chat_with_summary_memory(conversation, message):
    """
    Chat using summary memory.
    """
    return conversation.predict(input=message)


def create_entity_memory_example():
    """
    Example of entity memory for tracking specific entities.
    """
    from langchain.memory import EntityMemory
    
    llm = OpenAI(temperature=0)
    memory = EntityMemory(llm=llm)
    
    return memory


if __name__ == "__main__":
    print("Testing Summary Memory")
    print("=" * 50)
    
    conversation = create_conversation_with_summary_memory()
    
    response1 = chat_with_summary_memory(conversation, "Hi, my name is Alice and I like cooking.")
    print(f"User: Hi, my name is Alice and I like cooking.")
    print(f"AI: {response1}")
    print("-" * 50)
    
    response2 = chat_with_summary_memory(conversation, "What's my name?")
    print(f"User: What's my name?")
    print(f"AI: {response2}")
    print("-" * 50)
    
    print("\nMemory Summary:")
    print(conversation.memory.buffer)
