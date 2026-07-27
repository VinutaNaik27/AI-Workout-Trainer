import numpy as np


class AngleCalculator:
    """
    Calculates joint angles from MediaPipe landmarks.
    """

    @staticmethod
    def calculate_angle(a, b, c):
        """
        Calculates the angle (in degrees) between three points.

        Parameters:
            a, b, c : [x, y]

        Returns:
            float : angle in degrees
        """

        a = np.array(a)
        b = np.array(b)
        c = np.array(c)

        radians = (
            np.arctan2(c[1] - b[1], c[0] - b[0])
            - np.arctan2(a[1] - b[1], a[0] - b[0])
        )

        angle = abs(radians * 180.0 / np.pi)

        if angle > 180:
            angle = 360 - angle

        return angle

    @staticmethod
    def get_landmark(landmarks, index):
        """
        Returns x,y coordinates of a landmark.
        """
        return [
            landmarks[index].x,
            landmarks[index].y
        ]

    @classmethod
    def elbow_angle(cls, landmarks, side="left"):
        if side.lower() == "left":
            shoulder = cls.get_landmark(landmarks, 11)
            elbow = cls.get_landmark(landmarks, 13)
            wrist = cls.get_landmark(landmarks, 15)
        else:
            shoulder = cls.get_landmark(landmarks, 12)
            elbow = cls.get_landmark(landmarks, 14)
            wrist = cls.get_landmark(landmarks, 16)

        return cls.calculate_angle(
            shoulder,
            elbow,
            wrist
        )

    @classmethod
    def knee_angle(cls, landmarks, side="left"):
        if side.lower() == "left":
            hip = cls.get_landmark(landmarks, 23)
            knee = cls.get_landmark(landmarks, 25)
            ankle = cls.get_landmark(landmarks, 27)
        else:
            hip = cls.get_landmark(landmarks, 24)
            knee = cls.get_landmark(landmarks, 26)
            ankle = cls.get_landmark(landmarks, 28)

        return cls.calculate_angle(
            hip,
            knee,
            ankle
        )

    @classmethod
    def shoulder_angle(cls, landmarks, side="left"):
        if side.lower() == "left":
            hip = cls.get_landmark(landmarks, 23)
            shoulder = cls.get_landmark(landmarks, 11)
            elbow = cls.get_landmark(landmarks, 13)
        else:
            hip = cls.get_landmark(landmarks, 24)
            shoulder = cls.get_landmark(landmarks, 12)
            elbow = cls.get_landmark(landmarks, 14)

        return cls.calculate_angle(
            hip,
            shoulder,
            elbow
        )

    @classmethod
    def hip_angle(cls, landmarks, side="left"):
        if side.lower() == "left":
            shoulder = cls.get_landmark(landmarks, 11)
            hip = cls.get_landmark(landmarks, 23)
            knee = cls.get_landmark(landmarks, 25)
        else:
            shoulder = cls.get_landmark(landmarks, 12)
            hip = cls.get_landmark(landmarks, 24)
            knee = cls.get_landmark(landmarks, 26)

        return cls.calculate_angle(
            shoulder,
            hip,
            knee
        )