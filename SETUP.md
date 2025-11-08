# Setup Instructions for LLM Chat Application

## Prerequisites

- Python 3.8 or higher
- OpenAI API key

## Installation

1. **Clone the repository**

2. **Create virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key**
   
   Option A: Environment variable
   ```bash
   export OPENAI_API_KEY=your_api_key_here
   ```
   
   Option B: Edit `secret_key.py`
   ```python
   os.environ["OPENAI_API_KEY"] = "sk-your_actual_key_here"
   ```

## Running the Application

### Streamlit Web App
```bash
streamlit run main.py
```

### Command Line Interface
```bash
python cli.py
```

### Run Examples
```bash
# Basic LLM usage
python basic_llm_example.py

# Chain examples
python chain_example.py

# Memory examples
python memory_example.py

# Agent examples
python agents_example.py
```

## Getting OpenAI API Key

1. Go to https://platform.openai.com/
2. Create an account or log in
3. Navigate to API keys
4. Create a new secret key
5. Note: You get $5 free credit for new accounts

## Troubleshooting

- **API Key Error**: Make sure your key starts with `sk-`
- **Rate Limiting**: Wait a few seconds between requests
- **Import Errors**: Ensure all packages are installed
