import streamlit as st

# -------------------------
# Page Configuration
# -------------------------

st.set_page_config(
    page_title="AI Gym & Fitness Assistant",
    page_icon="🏋️",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------

st.markdown("""
<style>

.stApp{
    background-color:#0F172A;
}

h1,h2,h3,h4{
    color:white;
}

.hero{
    background:linear-gradient(135deg,#1E293B,#111827);
    padding:35px;
    border-radius:20px;
    text-align:center;
    box-shadow:0px 0px 20px rgba(0,0,0,0.3);
    margin-bottom:25px;
}

.hero h1{
    font-size:55px;
    color:white;
}

.hero p{
    color:#CBD5E1;
    font-size:20px;
}

.feature{
    background:#1E293B;
    padding:25px;
    border-radius:15px;
    text-align:center;
    transition:0.3s;
    box-shadow:0px 5px 15px rgba(0,0,0,0.25);
}

.feature:hover{
    transform:scale(1.03);
}

.feature h3{
    color:white;
}

.feature p{
    color:#CBD5E1;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Hero Section
# -------------------------

st.markdown("""
<div class="hero">
<h1>🏋️ AI Gym & Fitness Assistant</h1>

<p>
Your Personal AI Fitness Coach powered by Computer Vision,
Workout Analytics and Intelligent Diet Recommendations.
</p>

</div>
""", unsafe_allow_html=True)

# -------------------------
# Features
# -------------------------

st.subheader("🚀 Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature">
    <h2>⚖️</h2>
    <h3>BMI Calculator</h3>
    <p>Calculate BMI and ideal calorie intake.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="feature">
    <h2>🥗</h2>
    <h3>Diet Planner</h3>
    <p>Receive AI-generated meal plans according to your BMI.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="feature">
    <h2>💪</h2>
    <h3>Workout Trainer</h3>
    <p>Real-time pose detection and automatic repetition counting.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="feature">
    <h2>🤖</h2>
    <h3>AI Gym Buddy</h3>
    <p>Ask fitness questions and receive personalized guidance.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="feature">
    <h2>📊</h2>
    <h3>Progress Dashboard</h3>
    <p>Track workouts, calories burned, BMI and water intake.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="feature">
    <h2>🔥</h2>
    <h3>Fitness Analytics</h3>
    <p>Visualize workout performance and monitor your progress.</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------------
# Statistics Section
# -------------------------

st.markdown("---")

c1, c2, c3, c4 = st.columns(4)

c1.metric("💪 Features", "6")
c2.metric("🤖 AI Powered", "Yes")
c3.metric("📷 Pose Detection", "Live")
c4.metric("📈 Progress Tracking", "Enabled")

# -------------------------
# Footer
# -------------------------

st.markdown("""
<div class="footer">

Made with ❤️ using <b>Streamlit</b>, <b>MediaPipe</b>, <b>OpenCV</b> and <b>SQLite</b>

</div>
""", unsafe_allow_html=True)