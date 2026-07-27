from modules.angle_calculator import AngleCalculator
import cv2
import mediapipe as mp

mp_draw = mp.solutions.drawing_utils


class ExerciseDetector:

    def __init__(self):
        self.counter = 0
        self.stage = "Down"

    def process(self, img, results, exercise):

        landmarks = results.pose_landmarks.landmark

        angle = 0
        joint = landmarks[13]

        # =====================================================
        # ARMS
        # =====================================================

        if exercise in ["Arm Bend", "Hammer Curl"]:

            angle = AngleCalculator.elbow_angle(landmarks, "left")
            joint = landmarks[13]

            # --- FIX: this branch previously never updated stage/counter ---
            if angle > 150:
                self.stage = "Straight"

            elif angle < 70 and self.stage == "Straight":
                self.stage = "Bent"
                self.counter += 1
            # -----------------------------------------------------------------

        elif exercise == "Arm Extension":

            angle = AngleCalculator.elbow_angle(landmarks, "left")
            joint = landmarks[13]

            if angle < 70:
                self.stage = "Bent"

            elif angle > 160 and self.stage == "Bent":
                self.stage = "Straight"
                self.counter += 1

        # =====================================================
        # SHOULDERS
        # =====================================================

        elif exercise in [
            "Shoulder Raise",
            "Side Arm Raise"
        ]:

            angle = AngleCalculator.shoulder_angle(landmarks, "left")
            joint = landmarks[11]

            if angle > 150:
                self.stage = "Down"

            elif angle < 80 and self.stage == "Down":
                self.stage = "Up"
                self.counter += 1

        # =====================================================
        # LEGS
        # =====================================================

        elif exercise in [
            "Knee Bend",
            "Half Squat"
        ]:

            angle = AngleCalculator.knee_angle(landmarks, "left")
            joint = landmarks[25]

            if angle > 170:
                self.stage = "Standing"

            elif angle < 120 and self.stage == "Standing":
                self.stage = "Bent"
                self.counter += 1

        elif exercise == "Standing Knee Lift":

            angle = AngleCalculator.hip_angle(landmarks, "left")
            joint = landmarks[23]

            if angle > 160:
                self.stage = "Down"

            elif angle < 90 and self.stage == "Down":
                self.stage = "Lifted"
                self.counter += 1

        # =====================================================
        # CORE
        # =====================================================

        elif exercise in [
            "Standing Side Bend",
            "Standing Twist",
            "March in Place"
        ]:

            angle = AngleCalculator.hip_angle(landmarks, "left")
            joint = landmarks[23]

            if angle > 160:
                self.stage = "Straight"

            elif angle < 100 and self.stage == "Straight":
                self.stage = "Bent"
                self.counter += 1

        # =====================================================
        # DRAW JOINT ANGLE
        # =====================================================

        h, w, _ = img.shape

        cv2.putText(
            img,
            f"{int(angle)}°",
            (
                int(joint.x * w),
                int(joint.y * h)
            ),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        # =====================================================
        # DISPLAY REP COUNT
        # =====================================================

        cv2.putText(
            img,
            f"Reps : {self.counter}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255,255,255),
            2
        )

        # =====================================================
        # DISPLAY STAGE
        # =====================================================

        cv2.putText(
            img,
            f"Stage : {self.stage}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,255),
            2
        )

        return img, angle, self.counter, self.stage