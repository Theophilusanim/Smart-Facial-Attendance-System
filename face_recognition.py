"""
Face detection logic using OpenCV Haar Cascade.
"""

import cv2

# Load the default Haar Cascade for face detection (once, globally)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def detect_faces(frame_rgb):
    """
    Detect faces in an RGB image (numpy array).
    Returns a list of rectangles: (x, y, w, h)
    """
    # Convert RGB to grayscale for detection
    gray = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
    return faces
