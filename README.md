# AI Coach for Fitness Posture Correction

## Project Overview
AI Coach for Fitness Posture Correction is an intelligent system that helps users perform exercises with the correct posture. The system uses Artificial Intelligence and Computer Vision to monitor body movements and give real-time feedback. It works with a live webcam or uploaded workout videos to analyze posture and detect mistakes during exercise.

## Problem Statement
Incorrect exercise posture is one of the major reasons for gym injuries. Many people do not have access to professional trainers during workouts. This project provides an affordable and automated solution to guide users while exercising.

## Features
- Real-time posture detection using live camera
- Upload recorded workout videos for analysis
- Detection of 33 body landmarks for accurate tracking
- Joint angle calculation for posture evaluation
- Color-based feedback (Green = Correct posture, Red = Incorrect posture)
- Exercise classification using machine learning
- Performance analytics such as repetition counting and movement tracking

## Technologies Used
- Python
- Flask
- MediaPipe Pose Estimation
- OpenCV
- Machine Learning (Random Forest)
- HTML
- CSS
- JavaScript

## How the System Works
1. The system captures body movements using a webcam or uploaded video.
2. MediaPipe detects 33 body landmarks.
3. Joint angles are calculated from these landmarks.
4. The trained machine learning model analyzes the posture.
5. The system provides real-time feedback to help users correct their form.

## Applications
- Home fitness training
- Gym workout monitoring
- Physiotherapy and rehabilitation exercises
- Online fitness coaching

## Key Achievements
- Detection of 33 body landmarks
- Classification of 15+ exercise types
- Real-time feedback within milliseconds
- High posture detection accuracy using machine learning

## Future Improvements
- Support for more exercise types
- Mobile application integration
- Advanced performance analytics
- Personalized workout recommendations

## Conclusion
This project demonstrates how Artificial Intelligence and Computer Vision can be used to improve fitness training by providing real-time posture correction. It helps users exercise safely and effectively without requiring constant supervision from professional trainers.