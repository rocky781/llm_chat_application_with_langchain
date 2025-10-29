"""
LangChain Concepts Overview

This file provides an overview of the key concepts covered in this project.

1. LLM (Large Language Model)
   - Foundation models like GPT-3.5, GPT-4
   - Used for text generation and understanding

2. Prompt Templates
   - Dynamic prompt generation with variables
   - Reusable prompt patterns

3. Chains
   - LLMChain: Simple chain with prompt and LLM
   - SequentialChain: Multi-step chains with shared variables
   - SimpleSequentialChain: Linear chain passing output to next

4. Agents
   - AI agents that can use external tools
   - Reasoning engine + tools = autonomous agents

5. Memory
   - ConversationBufferMemory: Full conversation history
   - ConversationBufferWindowMemory: Last k exchanges
   - ConversationSummaryMemory: Summarized history
"""

from langchain import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain
from langchain.memory import ConversationBufferMemory


__all__ = [
    "OpenAI",
    "PromptTemplate", 
    "LLMChain",
    "SequentialChain",
    "ConversationBufferMemory"
]
