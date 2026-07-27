# --By Vinuta Ishwar Naik--

# 🏋️ AI GYm and Fitness Assistant

A Streamlit-based AI fitness application that helps users perform exercises with real-time posture detection using **MediaPipe Pose**, **OpenCV**, and **Computer Vision**. The application automatically tracks body movements, calculates joint angles, counts exercise repetitions, provides AI-generated workout feedback, calculates BMI, tracks workout history, and stores user fitness data using SQLite.

The project acts as a virtual fitness assistant by monitoring exercises through a webcam and providing users with instant performance analysis and personalized fitness insights.

---

## 🚀 Features

### 👤 User Management

* Register multiple users
* Store user details
* Select an existing user for workouts
* Maintain personalized workout history

### 📊 BMI Calculator

* Calculate Body Mass Index (BMI)
* Display BMI category
* Estimate daily calorie requirements
* Store BMI details in the database

### 🏋️ AI Workout Trainer

* Live webcam streaming
* Human pose detection using MediaPipe
* Real-time body landmark detection
* Joint angle calculation
* Automatic repetition counting
* Exercise stage detection
* Live workout statistics
* AI-generated workout feedback

### 🥗 Diet Planner

* Suggest healthy diet plans
* Provide calorie-based meal recommendations
* Display nutritional guidance

### 🤖 AI Gym Buddy

* AI-powered fitness assistant
* Answer fitness-related questions
* Suggest exercise improvements
* Provide workout recommendations

### 📈 Dashboard

* View total workouts
* Total repetitions completed
* Workout duration
* Calories burned
* BMI information
* Water intake tracking

### 💾 Database Management

* Store user information
* Save workout history
* Track workout statistics
* Maintain fitness progress

---

# 🏃 Supported Exercises

## 💪 Arms

* Arm Bend
* Arm Extension


## 🦾 Shoulders

* Shoulder Raise
* Side Arm Raise


## 🦵 Legs

* Knee Bend
* Standing Knee Lift

## 🧘 Core

* Standing Side Bend
* Standing Twist
* March in Place

---

# 🛠️ Technologies Used

## Frontend

* Streamlit

## Backend

* Python

## Computer Vision

* OpenCV
* MediaPipe Pose

## Artificial Intelligence

* OpenAI API (Workout Feedback & Gym Buddy)

## Database

* SQLite

## Video Streaming

* Streamlit-WebRTC
* AV

## Numerical Computing

* NumPy

---

# 📂 Project Structure

```text
AI-Workout-Trainer/
│
├── app.py
├── database.py
├── gym.db
├── requirements.txt
├── README.md
│
├── pages/
│   ├── bmi_calculator.py
│   ├── work_trainer.py
│   ├── dashboard.py
│   ├── diet_planner.py
│   └── gym_buddy.py
│
├── modules/
│   ├── pose_detector.py
│   ├── angle_calculator.py
│   ├── exercise_detector.py
│   └── ai_feedback.py
│   |__diet.py
└── assets/
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone <repository-url>

cd AI-Workout-Trainer
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

```bash
streamlit run app.py
```

or

```bash
py -m streamlit run app.py
```

The application will start at

```text
http://localhost:8501
```

---

# 📖 How to Use

## Step 1: Register User

Open the BMI Calculator page and enter:

* Name
* Height
* Weight

The application calculates BMI automatically and stores the user information.

---

## Step 2: Select User

Navigate to the Workout Trainer page.

Choose a registered user from the dropdown list.

---

## Step 3: Select Exercise

Choose an exercise category:

* Arms
* Shoulders
* Legs
* Core

Then select the desired exercise.

---

## Step 4: Start Workout

Click the **Start Workout** button.

Allow webcam access.

Stand in front of the camera.

---

## Step 5: Real-Time Pose Detection

The application automatically:

* Detects body landmarks
* Draws the body skeleton
* Calculates joint angles
* Detects exercise stage
* Counts repetitions
* Displays live workout statistics

---

## Step 6: AI Feedback

Click **Get AI Feedback**.

The AI analyzes:

* Selected exercise
* Number of repetitions
* Joint angle
* Exercise performance

and generates personalized workout suggestions.

---

## Step 7: Save Workout

Click **Save Workout**.

The application stores:

* Workout duration
* Total repetitions
* Calories burned

into the SQLite database.

---

## Step 8: Dashboard

View updated fitness statistics including:

* Workout history
* Total repetitions
* Calories burned
* Water intake
* BMI

---

# 🔍 System Architecture

```text
                 User
                   │
                   ▼
          Streamlit Web Interface
                   │
                   ▼
         Webcam Video Capture
     (Streamlit-WebRTC + OpenCV)
                   │
                   ▼
         MediaPipe Pose Detection
                   │
                   ▼
         Body Landmark Detection
                   │
                   ▼
         Joint Angle Calculation
      (Elbow / Shoulder / Hip / Knee)
                   │
                   ▼
         Exercise Detection Module
                   │
                   ▼
      Rep Counting & Stage Detection
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
 AI Workout Feedback      Dashboard
         │                   │
         └─────────┬─────────┘
                   ▼
             SQLite Database
```

---

# 🧠 Working Principle

## User Registration

The user enters personal information such as name, height, and weight. These details are stored in the SQLite database.

---

## BMI Calculation

BMI is calculated using

```text
BMI = Weight (kg) / Height² (m²)
```

The user is categorized into:

* Underweight
* Normal
* Overweight
* Obese

The application also estimates daily calorie requirements.

---

## Pose Detection

MediaPipe Pose detects **33 body landmarks** from the webcam stream.

These landmarks include:

* Nose
* Eyes
* Shoulders
* Elbows
* Wrists
* Hips
* Knees
* Ankles

---

## Joint Angle Calculation

Joint angles are calculated for:

* Elbow
* Shoulder
* Hip
* Knee

These angles help determine the user's posture during exercises.

---

## Exercise Detection

The Exercise Detector analyzes joint angles to identify movement stages such as:

* Up
* Down
* Bent
* Straight
* Standing
* Lifted

Whenever a complete movement cycle is detected, the repetition counter is incremented automatically.

---

## AI Feedback

The AI module generates personalized fitness suggestions based on:

* Exercise type
* Number of repetitions
* Joint angle
* Exercise performance

---

## Workout Storage

Workout statistics are saved in SQLite, including:

* Workout count
* Repetitions
* Duration
* Calories burned

---

# 📦 Required Packages

```text
streamlit
streamlit-webrtc
opencv-python
mediapipe
numpy
av
sqlite3
python-dotenv
openai
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

# ⚠️ Limitations

* Requires a webcam for pose detection.
* Works best under good lighting conditions.
* Supports one user at a time.
* Detection accuracy depends on proper body visibility.
* Internet connection is required for AI-powered features.
* Some advanced exercises may require additional pose estimation logic.

---

# 🔮 Future Enhancements

* Add more exercise types.
* Real-time posture correction alerts.
* Voice-guided workout sessions.
* Personalized workout recommendations.
* Nutrition tracking.
* Workout progress charts.
* Mobile application.
* User authentication.
* Cloud database integration.
* Fitness report generation.
* Wearable device integration.

---

# 👨‍💻 Author

**Developed by:**

**Vinuta Ishwar Naik**

### Technologies Used

* Python
* Streamlit
* MediaPipe
* OpenCV
* NumPy
* SQLite
* Streamlit-WebRTC
* OpenAI API

---

## ⭐ Acknowledgement

This project was developed as part of an academic major project to demonstrate the application of **Artificial Intelligence**, **Computer Vision**, and **Pose Estimation** in the field of health and fitness. It showcases how modern AI technologies can assist users in monitoring workouts, improving exercise form, and maintaining personal fitness records through an interactive and user-friendly web application.