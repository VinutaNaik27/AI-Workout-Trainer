from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def get_diet_plan(weight, height, goal):

    prompt = f"""
    You are a professional fitness nutritionist.

    User Details:
    Weight: {weight} kg
    Height: {height} cm
    Goal: {goal}

    Create:

    1. Daily calorie recommendation
    2. Breakfast
    3. Lunch
    4. Evening Snack
    5. Dinner
    6. Protein recommendation
    7. Fitness tips

    Format the response properly.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert diet planner."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=700
    )

    return response.choices[0].message.content