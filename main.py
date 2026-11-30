import streamlit as st

st.title("Interactive Streamlit App")

name = st.text_input("Akshit:")

if st.button("Submit"):
  st.write(f"Hello, {name}! Welcome to Streamlit.")
