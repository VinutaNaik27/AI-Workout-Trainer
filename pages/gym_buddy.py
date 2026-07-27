import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

from database import (
    get_users,
    get_latest_user,
    save_workout,
    add_user,
    get_history
)

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


st.title("🤖 AI Gym Buddy")



users = get_users()
if len(users) == 0:
    st.warning("Please add a user from BMI Calculator first.")
    st.stop()

names = [u[0] for u in users]

selected_user = st.selectbox(
    "Select User",
    names
)

question = st.text_area(
    "Ask your fitness question",
    placeholder="Example: Suggest exercises for weight loss"
)


if st.button("Ask AI"):

    if question == "":
        st.warning("Enter a question.")
    else:

        prompt = f"""
        User Name : {selected_user}

        You are an AI Gym Trainer.

        Answer this question:

        {question}

        Give:
        • Exercise suggestions
        • Diet tips
        • Motivation
        • Safety advice
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional AI Fitness Coach."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        st.success(response.choices[0].message.content)