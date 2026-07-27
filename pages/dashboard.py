import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_users,get_latest_user,get_history

st.title("📊 Progress Dashboard")

users=get_users()

if users:

    names=[i[0] for i in users]

    selected=st.selectbox(
        "Select User",
        names
    )

    user=get_latest_user(selected)

    history=get_history(selected)

    (_,name,height,weight,bmi,calories,workouts,reps,duration,calories_burned,
    water)=user
    
  

    st.header("👤 User Information")

    c1,c2,c3,c4=st.columns(4)

    c1.metric("Name",name)
    c2.metric("Height",height)
    c3.metric("Weight",weight)
    c4.metric("BMI",round(bmi,2))

    st.metric(
        "Recommended Calories",
        calories
    )

    st.header("💪 Workout")

    col1,col2,col3=st.columns(3)

    col1.metric("Workouts",workouts)
    col2.metric("Reps",reps)
    col3.metric("Duration",duration)

    df = pd.DataFrame(
    history,
    columns=[
        "ID",
        "Weight",
        "BMI",
        "Calories",
        "Workouts",
        "Reps",
        "Duration",
        "Calories Burned",
        "Water Intake"
    ]
)
    st.dataframe(df)

    fig=px.line(
        df,
        x="ID",
        y="Weight",
        markers=True
    )

    st.plotly_chart(fig,use_container_width=True)

    fig=px.line(
        df,
        x="ID",
        y="BMI",
        markers=True
    )

    st.plotly_chart(fig,use_container_width=True)

else:

    st.warning("No User Found")