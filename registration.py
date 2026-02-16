"""
Student registration window for capturing student info and face image.
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QGroupBox, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap, QImage
from services.camera_service import CameraService
from core.face_recognition import detect_faces
import cv2
import os

def extract_face_region(image):
    faces = detect_faces(image)
    if len(faces) == 0:
        return None
    x, y, w, h = faces[0]  # Take the first detected face
    return image[y:y+h, x:x+w]

class RegistrationWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Register Employees")
        self.setMinimumSize(600, 500)
        self.init_ui()

        # Camera setup
        self.camera_service = CameraService()
        self.camera_timer = QTimer()
        self.camera_timer.timeout.connect(self.update_camera_feed)
        self.captured_face = None

        # Connect buttons
        self.capture_btn.clicked.connect(self.capture_face)
        self.register_btn.clicked.connect(self.register_student)

        self.start_camera()

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        # --- Employees Info Form ---
        form_group = QGroupBox("Employees Information")
        form_layout = QVBoxLayout(form_group)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Full Name")
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("Employees ID")
        self.course_input = QLineEdit()
        self.course_input.setPlaceholderText("Department")

        form_layout.addWidget(QLabel("Name:"))
        form_layout.addWidget(self.name_input)
        form_layout.addWidget(QLabel("Employees ID:"))
        form_layout.addWidget(self.id_input)
        form_layout.addWidget(QLabel("Department:"))
        form_layout.addWidget(self.course_input)

        main_layout.addWidget(form_group)

        # --- Camera Preview and Capture ---
        camera_group = QGroupBox("Face Capture")
        camera_layout = QVBoxLayout(camera_group)

        self.camera_label = QLabel("Camera preview will appear here")
        self.camera_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_label.setFixedSize(320, 240)
        self.capture_btn = QPushButton("📸 Capture Face")

        camera_layout.addWidget(self.camera_label)
        camera_layout.addWidget(self.capture_btn)

        main_layout.addWidget(camera_group)

        # --- Register Button ---
        self.register_btn = QPushButton("Register Employees")
        main_layout.addWidget(self.register_btn)

    def start_camera(self):
        if self.camera_service.start_camera():
            self.camera_timer.start(30)
        else:
            QMessageBox.warning(self, "Camera Error", "Could not start camera.")

    def update_camera_feed(self):
        frame = self.camera_service.get_frame()
        if frame is not None:
            height, width, channel = frame.shape
            bytes_per_line = 3 * width
            q_image = QImage(frame.data, width, height, bytes_per_line, QImage.Format_RGB888)
            self.camera_label.setPixmap(QPixmap.fromImage(q_image).scaled(
                self.camera_label.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
            ))
            self.current_frame = frame  # Save the latest frame for capture

    def capture_face(self):
        if hasattr(self, 'current_frame') and self.current_frame is not None:
            self.captured_face = self.current_frame.copy()
            QMessageBox.information(self, "Face Captured", "Face image has been captured!")
        else:
            QMessageBox.warning(self, "Capture Error", "No frame available to capture.")

    def register_student(self):
        if self.captured_face is None:
            QMessageBox.warning(self, "No Face", "Please capture a face before registering.")
            return
        name = self.name_input.text().strip()
        student_id = self.id_input.text().strip()
        course = self.course_input.text().strip()
        if not name or not student_id or not course:
            QMessageBox.warning(self, "Missing Info", "Please fill in all Employee information.")
            return

        # Extract face region
        face_img = extract_face_region(self.captured_face)
        if face_img is None:
            QMessageBox.warning(self, "No Face Detected", "No face detected in the captured image.")
            return

        # Save face image locally (for now)
        os.makedirs("assets/sample_faces", exist_ok=True)
        save_path = f"assets/sample_faces/{student_id}_{name.replace(' ', '_')}.png"
        cv2.imwrite(save_path, cv2.cvtColor(face_img, cv2.COLOR_RGB2BGR))

        # TODO: Extract face encoding and save with student info (for now, just save the image)
        QMessageBox.information(self, "Registered", f"Employee {name} registered and face saved!")

        # Optionally, clear the form
        self.name_input.clear()
        self.id_input.clear()
        self.course_input.clear()
        self.captured_face = None

    def closeEvent(self, event):
        self.camera_timer.stop()
        self.camera_service.stop_camera()
        event.accept()
