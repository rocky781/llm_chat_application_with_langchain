#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_helper import generate_restaurant_name_and_menu

def main():
    print("=" * 60)
    print("Restaurant Name Generator - CLI")
    print("=" * 60)
    print()
    
    cuisines = [
        "Indian", "American", "Mexican", "Italian", "Chinese",
        "Japanese", "Thai", "French", "Mediterranean", "Arabic"
    ]
    
    print("Available cuisines:")
    for i, cuisine in enumerate(cuisines, 1):
        print(f"  {i}. {cuisine}")
    print()
    
    try:
        choice = input("Enter cuisine number or name: ").strip()
        
        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(cuisines):
                cuisine = cuisines[index]
            else:
                print("Invalid choice!")
                return
        else:
            cuisine = choice.capitalize()
            if cuisine not in cuisines:
                print(f"Cuisine '{cuisine}' not found in list.")
                return
        
        print(f"\nGenerating restaurant name and menu for {cuisine} cuisine...")
        print("-" * 60)
        
        result = generate_restaurant_name_and_menu(cuisine)
        
        print(f"\nRestaurant Name: {result['restaurant_name'].strip()}")
        print("\nMenu Items:")
        menu_items = result['menu_items'].strip().split(",")
        for item in menu_items:
            print(f"  - {item.strip()}")
        
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
