import streamlit as st

st.title("Simple Calculator")

num1 = st.number_input("Enter first number",min_value=0)
num2 = st.number_input("Enter second number",min_value=0)

operation = st.selectbox("Select operation", ("Addition", "Subtraction", "Multiplication", "Division"))

if st.button("Calculate"):

    if operation == "Addition":
        addition = num1 + num2
        st.write("The result is", addition)
    elif operation == "Subtraction":
        subtraction = num1 - num2
        st.write("The result is", subtraction)
    elif operation == "Multiplication":
        multiplication = num1 * num2
        st.write("The result is", multiplication)
    elif operation == "Division":
        if num2 != 0:
            division = num1 / num2
            st.write("The result is", division)
        else:
            st.error("Error: Division by zero is not allowed.")