import numpy as np

def calculate_elbow_angle(landmarks):
    shoulder = landmarks[11]
    elbow = landmarks[13]
    wrist = landmarks[15]

    a = np.array([shoulder.x, shoulder.y])
    b = np.array([elbow.x, elbow.y])
    c = np.array([wrist.x, wrist.y])

    ba = a - b
    bc = c - b

    cosine = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
    angle = np.degrees(np.arccos(cosine))

    return angle
