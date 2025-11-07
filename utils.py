"""
Utility functions for text processing.

This module provides utility functions for processing text with LangChain.
"""


def clean_text(text):
    """
    Clean text by removing extra whitespace.
    """
    return " ".join(text.split())


def format_list(items, prefix="- "):
    """
    Format a list of items with a prefix.
    """
    return "\n".join([f"{prefix}{item}" for item in items])


def parse_comma_separated(text):
    """
    Parse comma-separated text into a list.
    """
    return [item.strip() for item in text.split(",")]


def truncate_text(text, max_length=100):
    """
    Truncate text to a maximum length.
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


if __name__ == "__main__":
    print("Testing Utilities")
    print("=" * 50)
    
    text = "  Hello   World  "
    print(f"Original: '{text}'")
    print(f"Cleaned: '{clean_text(text)}'")
    print("-" * 50)
    
    items = ["Apple", "Banana", "Cherry"]
    print("List formatting:")
    print(format_list(items))
