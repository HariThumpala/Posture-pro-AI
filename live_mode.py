import cv2
import mediapipe as mp
import joblib
import numpy as np
from angles import calculate_elbow_angle
from feedback import get_color

model = joblib.load("model.pkl")
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

def generate_live():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = pose.process(img_rgb)

        if result.pose_landmarks:
            landmarks = []
            for lm in result.pose_landmarks.landmark:
                landmarks.extend([lm.x, lm.y, lm.z, lm.visibility])

            prediction = model.predict([landmarks])[0]

            angle = calculate_elbow_angle(result.pose_landmarks.landmark)
            color = get_color(angle)

            cv2.putText(frame, f"Exercise: {prediction}",
                        (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    cap.release()
