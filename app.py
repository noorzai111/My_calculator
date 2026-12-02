import streamlit as st

st.title("📱 My First Calculator")
st.write("Welcome! This is your calculator app.")

num1 = st.number_input("Enter the first number:", value=0.0)
num2 = st.number_input("Enter the second number:", value=0.0)

operation = st.selectbox(
    "Choose an operation:",
    ("+ Addition", "- Subtraction", "* Multiplication", "/ Division")
)

if st.button("Calculate Result"):
    if operation == "+ Addition":
        result = num1 + num2
    elif operation == "- Subtraction":
        result = num1 - num2
    elif operation == "* Multiplication":
        result = num1 * num2
    elif operation == "/ Division":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Cannot divide by zero!"
            
    st.success(f"Result: {result}")
