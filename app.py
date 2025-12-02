import streamlit as st
from calculator import calculate

st.title("Advanced Calculator")

num1_str = st.text_input("1st number", "0")
operator = st.selectbox("Operator", ('+', '-', '*', '/', '**', '%'))
num2_str = st.text_input("2nd number", "0")

if st.button("Calculate"):
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
        result = calculate(num1, operator, num2)
        st.success(f"Result: {result}")
    except ValueError as e:
        st.error(f"Error: {e}")
    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")
