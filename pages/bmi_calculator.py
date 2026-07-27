import streamlit as st
from database import add_user

st.title("BMI Calculator")

name = st.text_input("Name")

height = st.number_input(
    "Height (cm)",
    100.0,
    250.0
)

weight = st.number_input(
    "Weight (kg)",
    20.0,
    250.0
)

if st.button("Calculate BMI"):

    bmi = weight / ((height/100)**2)

    calories = int(weight*24)

    st.success(f"Your BMI is {bmi:.2f}")

    add_user(
        name,
        height,
        weight,
        bmi,
        calories
    )

    st.success("Information Saved")