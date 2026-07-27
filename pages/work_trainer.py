import streamlit as st
from streamlit_webrtc import (
    webrtc_streamer,
    VideoProcessorBase,
    WebRtcMode,
    RTCConfiguration
)
import av
import cv2
import time
import threading

from modules.pose_detector import PoseDetector
from modules.exercise_detector import ExerciseDetector
from modules.ai_feedback import get_feedback

from database import (
    get_users,
    get_latest_user,
    save_workout
)

# ─────────────────────────────────────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(page_title="AI Workout Trainer", layout="wide")
st.title("🏋 AI Workout Trainer")


# ─────────────────────────────────────────────────────────────────────────────
# Users
# ─────────────────────────────────────────────────────────────────────────────
users = [u[0] for u in get_users()]

if not users:
    st.warning("Please add a user first from BMI Calculator.")
    st.stop()

selected_user = st.selectbox("Select User", users)


# ─────────────────────────────────────────────────────────────────────────────
# Exercise Selection
# ─────────────────────────────────────────────────────────────────────────────
category = st.selectbox("Exercise Category", ["Arms", "Legs", "Shoulders", "Core"])

exercise_dict = {
    "Arms":      ["Arm Bend", "Arm Extension"],
    "Shoulders": ["Shoulder Raise", "Side Arm Raise"],
    "Legs":      ["Knee Bend", "Standing Knee Lift"],
    "Core":      ["Standing Side Bend", "Standing Twist", "March in Place"],
}

exercise = st.selectbox("Choose Exercise", exercise_dict[category])


# ─────────────────────────────────────────────────────────────────────────────
# Feedback Map
# ─────────────────────────────────────────────────────────────────────────────
FEEDBACK_MAP = {
    "Arm Bend":           {"Straight": "⬇ Bend your arm more.",        "Bent": "✅ Good Form!"},
    "Hammer Curl":        {"Straight": "⬇ Curl your arm up.",           "Bent": "✅ Good Form!"},
    "Arm Extension":      {"Bent":     "⚠ Straighten your arm.",        "Straight": "✅ Good Form!"},
    "Shoulder Raise":     {"Down":     "⚠ Raise your arm higher.",      "Up": "✅ Good Form!"},
    "Side Arm Raise":     {"Down":     "⚠ Lift your arm sideways.",     "Up": "✅ Good Form!"},
    "Knee Bend":          {"Standing": "⚠ Bend your knees more.",       "Bent": "✅ Good Squat!"},
    "Half Squat":         {"Standing": "⚠ Bend your knees more.",       "Bent": "✅ Good Squat!"},
    "Standing Knee Lift": {"Down":     "⚠ Lift your knee higher.",      "Lifted": "✅ Good Knee Lift!"},
    "Standing Side Bend": {"Straight": "↔ Bend sideways at the waist.", "Bent": "✅ Good Side Bend!"},
    "Standing Twist":     {"Straight": "🔄 Rotate your torso smoothly.","Bent": "✅ Nice Twist!"},
    "March in Place":     {"Straight": "⚠ Lift your knees higher.",     "Bent": "✅ Good March!"},
}

def get_stage_feedback(exercise_name, stage):
    return FEEDBACK_MAP.get(exercise_name, {}).get(stage, "Keep going...")


# ─────────────────────────────────────────────────────────────────────────────
# Session State — initialise once
# ─────────────────────────────────────────────────────────────────────────────
for key, default in [
    ("reps", 0),
    ("stage", "-"),
    ("angle", 0),
    ("start_time", None),
    ("workout_started", False),
]:
    if key not in st.session_state:
        st.session_state[key] = default


# ─────────────────────────────────────────────────────────────────────────────
# Shared PoseDetector — created once per session, never recreated
# ─────────────────────────────────────────────────────────────────────────────
if "pose" not in st.session_state:
    st.session_state.pose = PoseDetector()

pose = st.session_state.pose


# ─────────────────────────────────────────────────────────────────────────────
# Video Processor
# Kept stable across rerenders by caching it in session_state.
# Exercise changes and workout start/stop are communicated via thread-safe
# attributes — never by recreating the processor.
# ─────────────────────────────────────────────────────────────────────────────
class VideoProcessor(VideoProcessorBase):

    def __init__(self):
        self.detector = ExerciseDetector()
        self._lock = threading.Lock()

        # Mutable state written from the main thread, read in recv()
        self._exercise = "Arm Bend"
        self._workout_started = False

        # Output state read from the main thread
        self.angle = 0
        self.reps = 0
        self.stage = "-"
        self.feedback = "Waiting for exercise..."

    # ── Thread-safe properties used by the main thread ──────────────────────

    @property
    def exercise(self):
        with self._lock:
            return self._exercise

    @exercise.setter
    def exercise(self, value):
        with self._lock:
            if self._exercise != value:
                self._exercise = value
                # Reset counters when exercise changes
                self.reps = 0
                self.stage = "-"
                self.detector.counter = 0
                self.detector.stage = "Down"

    @property
    def workout_started(self):
        with self._lock:
            return self._workout_started

    @workout_started.setter
    def workout_started(self, value):
        with self._lock:
            self._workout_started = value

    def start_workout(self):
        """Reset everything and start the workout."""
        with self._lock:
            self._workout_started = True
            self.reps = 0
            self.angle = 0
            self.stage = "-"
            self.feedback = "Workout Started!"
            self.detector.counter = 0
            self.detector.stage = "Down"

    def stop_workout(self):
        with self._lock:
            self._workout_started = False
            self.feedback = "Workout Stopped."

    # ── Frame processing (runs in a background thread) ──────────────────────

    def recv(self, frame):
        try:
            img = frame.to_ndarray(format="bgr24")
            img = cv2.resize(img, (640, 480))

            img, results = pose.process_frame(img)

            # Snapshot shared state under lock so the main thread can't
            # mutate it mid-frame
            with self._lock:
                ex = self._exercise
                started = self._workout_started

            if results.pose_landmarks and started:
                img, angle, counter, stage = self.detector.process(img, results, ex)

                # Write outputs — no lock needed here because Python
                # attribute assignment is atomic for simple types, and
                # the main thread only reads (never writes) these fields.
                self.angle = angle
                self.reps = counter
                self.stage = stage
                self.feedback = get_stage_feedback(ex, stage)

            return av.VideoFrame.from_ndarray(img, format="bgr24")

        except Exception as e:
            print("recv() error:", e)
            return frame


# ─────────────────────────────────────────────────────────────────────────────
# WebRTC — single stable instance

# Streamlit re-runs don't recreate the processor because the key never
# changes. Exercise / start / stop signals are pushed into the existing
# processor via its thread-safe properties above.
# ─────────────────────────────────────────────────────────────────────────────
RTC_CONFIGURATION = RTCConfiguration({
    "iceServers": [
        # Primary Google STUN
        {"urls": ["stun:stun.l.google.com:19302"]},
        # Fallback STUN servers for NAT traversal robustness
        {"urls": ["stun:stun1.l.google.com:19302"]},
        {"urls": ["stun:stun2.l.google.com:19302"]},
    ]
})

ctx = webrtc_streamer(
    key="trainer",                       # Must never change — keeps the stream alive across rerenders
    mode=WebRtcMode.SENDRECV,
    rtc_configuration=RTC_CONFIGURATION,
    video_processor_factory=VideoProcessor,
    async_processing=True,
    media_stream_constraints={
        "video": {"width": 640, "height": 480, "frameRate": 15},
        "audio": False,
    },
    # Disable the built-in "SELECT DEVICE" button hiding so the stream
    # widget is always visible and can auto-reconnect
    desired_playing_state=None,
)


# ─────────────────────────────────────────────────────────────────────────────
# Connection Diagnostics
# ─────────────────────────────────────────────────────────────────────────────
if ctx.state.signalling and not ctx.state.playing:
    st.warning(
        "⏳ Connecting to camera… if this persists, check camera permissions "
        "and make sure the app is served over HTTPS (or localhost)."
    )
elif not ctx.state.playing:
    st.info(
        "📷 Click **START** on the video widget above and allow camera access. "
        "If it still won't connect, disable firewall/antivirus webcam protection "
        "or try a different network."
    )

# ─────────────────────────────────────────────────────────────────────────────
# Auto-refresh — ONLY when stream is active, and only to update the stats
# display. The refresh does NOT recreate the processor.
# ─────────────────────────────────────────────────────────────────────────────
if ctx.state.playing:
    # Import here so it's a no-op when the stream is stopped
    from streamlit_autorefresh import st_autorefresh
    # 1000 ms is gentler on the browser than 700 ms
    st_autorefresh(interval=1000, key="live_refresh")


# ─────────────────────────────────────────────────────────────────────────────
# Keep processor's exercise in sync (safe: uses the property setter)
# ─────────────────────────────────────────────────────────────────────────────
if ctx.video_processor:
    ctx.video_processor.exercise = exercise   # setter handles equality check + reset


# ─────────────────────────────────────────────────────────────────────────────
# Workout Controls
# ─────────────────────────────────────────────────────────────────────────────
col_start, col_stop = st.columns(2)

with col_start:
    if st.button("▶ Start Workout", use_container_width=True):
        if not ctx.video_processor:
            st.error("Camera isn't connected yet — start the video stream above first.")
        else:
            st.session_state.workout_started = True
            st.session_state.start_time = time.time()
            ctx.video_processor.start_workout()
            st.success("✅ Workout Started!")

with col_stop:
    if st.button("⏹ Stop Workout", use_container_width=True):
        st.session_state.workout_started = False
        if ctx.video_processor:
            ctx.video_processor.stop_workout()
        st.info("Workout Stopped.")


# ─────────────────────────────────────────────────────────────────────────────
# Live Stats
# ─────────────────────────────────────────────────────────────────────────────
c1, c2, c3 = st.columns(3)

if ctx.video_processor:
    c1.metric("Repetitions", ctx.video_processor.reps)
    c2.metric("Stage",       ctx.video_processor.stage)
    c3.metric("Angle",       int(ctx.video_processor.angle))
else:
    c1.metric("Repetitions", "-")
    c2.metric("Stage",       "-")
    c3.metric("Angle",       "-")


# ─────────────────────────────────────────────────────────────────────────────
# Live Exercise Feedback
# ─────────────────────────────────────────────────────────────────────────────
if ctx.video_processor:
    st.subheader("🏋 Exercise Feedback")
    st.info(ctx.video_processor.feedback)


# ─────────────────────────────────────────────────────────────────────────────
# AI Feedback
# ─────────────────────────────────────────────────────────────────────────────
if st.button("🤖 Get AI Feedback"):
    reps  = ctx.video_processor.reps  if ctx.video_processor else 0
    angle = ctx.video_processor.angle if ctx.video_processor else 0
    st.success(get_feedback(exercise, reps, angle))


# ─────────────────────────────────────────────────────────────────────────────
# Save Workout
# ─────────────────────────────────────────────────────────────────────────────
if st.button("💾 Save Workout"):
    duration = 0
    reps     = ctx.video_processor.reps if ctx.video_processor else 0
    


    if st.session_state.start_time is not None:
        duration = int((time.time() - st.session_state.start_time) / 60)

    save_workout(selected_user, reps, duration)
    st.success(f"✅ Workout Saved — {reps} reps, {duration} min")


# ─────────────────────────────────────────────────────────────────────────────
# Dashboard
# ─────────────────────────────────────────────────────────────────────────────
user = get_latest_user(selected_user)

if user:
    (_id, name, height, weight, bmi, calories,
     workouts, reps, duration, calories_burned, water) = user

    st.divider()
    st.subheader("📊 Workout Statistics")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Workouts",  workouts)
    col2.metric("Total Reps",      reps)
    col3.metric("Duration",        f"{duration} min")
    col4.metric("Calories Burned", f"{calories_burned} kcal")

    st.metric("Current BMI",   f"{round(bmi, 2)} kg/m²")
    st.metric("Water Intake",  f"{water} L")
