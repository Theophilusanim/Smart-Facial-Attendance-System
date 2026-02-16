"""
Camera service for webcam initialization and frame capture.
"""

import cv2

class CameraService:
    def __init__(self, camera_index=0):
        """Initialize the camera service."""
        self.camera_index = camera_index
        self.cap = None

    def start_camera(self):
        """Start the webcam."""
        if self.cap is not None and self.cap.isOpened():
            return True  # Already started
        self.cap = cv2.VideoCapture(self.camera_index)
        return self.cap.isOpened()

    def get_frame(self):
        """Get the latest frame from the webcam as an RGB numpy array."""
        if self.cap is not None and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
            
                # Convert BGR (OpenCV default) to RGB
                return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return None

    def stop_camera(self):
        """Release the webcam."""
        if self.cap is not None:
            self.cap.release()
            self.cap = None
