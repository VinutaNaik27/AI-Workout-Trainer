from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def get_feedback(exercise, reps, angle):
    """
    Returns AI workout feedback.
    """

    prompt = f"""
    Exercise: {exercise}

    Repetitions completed: {reps}

    Current joint angle: {angle:.1f} degrees

    Give:
    1. Form correction
    2. Motivation
    3. Safety advice

    Keep the answer under 100 words.
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert AI fitness coach."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"AI Error: {e}"