"""
Constants used throughout the application.
"""

OPENAI_MODEL = "gpt-3.5-turbo-instruct"

DEFAULT_TEMPERATURE = 0.7

MAX_TOKENS = 1000

CUISINES = [
    "Indian",
    "American", 
    "Mexican",
    "Italian",
    "Chinese",
    "Japanese",
    "Thai",
    "French",
    "Mediterranean",
    "Arabic"
]

APP_TITLE = "Restaurant Name Generator"
APP_ICON = "🍽️"

ERROR_MESSAGES = {
    "no_api_key": "Please set your OpenAI API key in secret_key.py",
    "api_error": "Error calling OpenAI API. Please check your API key.",
    "invalid_cuisine": "Please select a valid cuisine."
}

SUCCESS_MESSAGES = {
    "restaurant_generated": "Restaurant name generated successfully!",
    "menu_generated": "Menu items generated successfully!"
}
