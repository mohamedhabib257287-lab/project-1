import streamlit as st

st.title("Add Two Numbers")

num1 = st.number_input("First number", value=0)
num2 = st.number_input("Second number", value=0)

if st.button("Calculate"):
    result = num1 + num2
    st.success(f"Result = {result}")