import os

SECRET_KEY_PLACEHOLDER = "sk-YOUR_API_KEY_HERE"

def get_api_key():
    """
    Get the OpenAI API key from environment or secret_key.py
    """
    api_key = os.environ.get("OPENAI_API_KEY")
    
    if api_key:
        return api_key
    
    try:
        from secret_key import OPENAI_API_KEY
        return OPENAI_API_KEY
    except ImportError:
        return SECRET_KEY_PLACEHOLDER


def validate_api_key(api_key):
    """
    Validate if the API key is properly set.
    """
    if not api_key or api_key == SECRET_KEY_PLACEHOLDER:
        return False
    return api_key.startswith("sk-")


def set_api_key(api_key):
    """
    Set the API key in environment variable.
    """
    os.environ["OPENAI_API_KEY"] = api_key


if __name__ == "__main__":
    key = get_api_key()
    print(f"API Key loaded: {'Yes' if validate_api_key(key) else 'No'}")
    print(f"Key starts with 'sk-': {key.startswith('sk-') if key else 'No key'}")
