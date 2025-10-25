# LLM Chat Application with LangChain

A chat application built using OpenAI API and LangChain framework.

## Overview

This project demonstrates the fundamentals of LangChain, a powerful framework for building applications powered by Large Language Models (LLMs).

## What is LangChain?

LangChain is a framework that allows you to build applications on top of LLMs. It addresses several limitations when building LLM-based applications:

- **Cost**: Using OpenAI API has associated costs
- **Knowledge Cutoff**: LLMs like GPT have limited knowledge (e.g., September 2021)
- **No Access to Internal Data**: LLMs cannot access your organization's private data

LangChain provides:
- Integration with multiple LLMs (OpenAI, Hugging Face, etc.)
- Tools for external data sources (Google, Wikipedia, etc.)
- Chain composition for complex workflows
- Memory for conversation context

## Project Structure

```
llm_chat_application_with_langchain/
├── main.py                    # Streamlit web app
├── langchain_helper.py        # Core LangChain functions
├── agents_example.py          # Agent examples with tools
├── memory_example.py          # Conversation memory examples
├── secret_key.py              # API key configuration
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Installation

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up your OpenAI API key:
   - Get your API key from https://platform.openai.com/
   - Update `secret_key.py` with your key

## Usage

### Running the Streamlit App

```bash
streamlit run main.py
```

This will open a web interface where you can:
1. Select a cuisine type from the sidebar
2. Get a fancy restaurant name
3. See menu items for that restaurant

### Running Examples

```bash
# Test restaurant name generator
python langchain_helper.py

# Test agents
python agents_example.py

# Test memory
python memory_example.py
```

## Key Concepts Covered

1. **LLM (Large Language Model)**: Using OpenAI's GPT models
2. **Prompt Templates**: Dynamic prompt generation
3. **Chains**: 
   - LLM Chain: Simple chain with prompt and LLM
   - Sequential Chain: Multi-step chains
   - Simple Sequential Chain: Linear multi-step chains
4. **Agents**: AI agents that can use external tools
5. **Memory**: Conversation memory for chat applications

## Credits

Tutorial by [codebasics](https://www.youtube.com/@codebasics)
