import streamlit as st
from langchain_helper import generate_restaurant_name_and_menu


st.title("🍽️ Restaurant Name Generator")

cuisine = st.sidebar.selectbox(
    "Pick a cuisine",
    ("Indian", "American", "Mexican", "Italian", "Chinese", "Japanese", "Thai", "French", "Mediterranean", "Arabic")
)

if cuisine:
    response = generate_restaurant_name_and_menu(cuisine)
    
    st.header(response["restaurant_name"].strip())
    
    menu_items = response["menu_items"].strip()
    menu_list = menu_items.split(",")
    
    st.subheader("Menu Items")
    for item in menu_list:
        st.write(f"- {item.strip()}")
