import os
from langchain import OpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.memory import ConversationBufferWindowMemory

os.environ["OPENAI_API_KEY"] = "sk-YOUR_API_KEY_HERE"


llm = OpenAI(temperature=0.7)


def create_conversation_with_memory():
    """
    Create a conversation chain with memory.
    
    Returns:
        Conversation chain with buffer memory
    """
    memory = ConversationBufferMemory()
    
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=True
    )
    
    return conversation


def create_conversation_with_window_memory(k=1):
    """
    Create a conversation chain with window-based memory.
    
    Args:
        k: Number of past exchanges to remember
        
    Returns:
        Conversation chain with window memory
    """
    memory = ConversationBufferWindowMemory(k=k)
    
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=True
    )
    
    return conversation


def chat_with_memory(conversation, message):
    """
    Send a message to the conversation and get response.
    
    Args:
        conversation: The conversation chain
        message: The message to send
        
    Returns:
        AI response
    """
    return conversation.predict(input=message)


if __name__ == "__main__":
    print("Testing Conversation with Memory")
    print("=" * 50)
    
    conversation = create_conversation_with_memory()
    
    response1 = chat_with_memory(conversation, "Who won the first Cricket World Cup?")
    print(f"User: Who won the first Cricket World Cup?")
    print(f"AI: {response1}")
    print("-" * 50)
    
    response2 = chat_with_memory(conversation, "What is five plus five?")
    print(f"User: What is five plus five?")
    print(f"AI: {response2}")
    print("-" * 50)
    
    response3 = chat_with_memory(conversation, "Who was the captain of the winning team?")
    print(f"User: Who was the captain of the winning team?")
    print(f"AI: {response3}")
    print("-" * 50)
    
    print("\nMemory Buffer:")
    print(conversation.memory.buffer)
