import streamlit as st
from modules.diet import get_diet_plan

st.title("🥗 AI Diet Planner")

st.write("Generate a personalized diet plan using AI.")

weight = st.number_input(
    "Enter Weight (kg)",
    min_value=20.0,
    max_value=250.0,
    value=70.0
)

height = st.number_input(
    "Enter Height (cm)",
    min_value=100.0,
    max_value=250.0,
    value=170.0
)

goal = st.selectbox(
    "Select Goal",
    [
        "Weight Loss",
        "Muscle Gain",
        "Maintenance"
    ]
)

if st.button("Generate Diet"):

    with st.spinner("Generating AI Diet Plan..."):

        plan = get_diet_plan(
            weight,
            height,
            goal
        )

    st.success("Diet Plan Generated Successfully")

    st.markdown(plan)