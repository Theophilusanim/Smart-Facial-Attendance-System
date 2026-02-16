"""
Attendance session window for real-time face recognition and logging.
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QGroupBox, QListWidget, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QImage
from services.camera_service import CameraService
from PyQt5.QtCore import QTimer

class AttendanceWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Attendance Session")
        self.setMinimumSize(800, 600)
        self.init_ui()

        # Camera setup
        self.camera_service = CameraService()
        self.camera_timer = QTimer()
        self.camera_timer.timeout.connect(self.update_camera_feed)
        self.is_attendance_active = False

        self.btn_start.clicked.connect(self.start_attendance)
        self.btn_stop.clicked.connect(self.stop_attendance)

    def init_ui(self):
        main_layout = QHBoxLayout(self)

        # --- Left: Camera Preview and Controls ---
        left_panel = QVBoxLayout()
        camera_group = QGroupBox("Camera Preview")
        camera_layout = QVBoxLayout(camera_group)

        self.camera_label = QLabel("Camera preview will appear here")
        self.camera_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_label.setFixedSize(400, 300)
        camera_layout.addWidget(self.camera_label)

        self.btn_start = QPushButton("▶️ Start Attendance")
        self.btn_stop = QPushButton("⏹️ Stop Attendance")
        self.btn_stop.setEnabled(False)
        camera_layout.addWidget(self.btn_start)
        camera_layout.addWidget(self.btn_stop)

        left_panel.addWidget(camera_group)
        left_panel.addStretch()

        # --- Right: Attendance Log ---
        right_panel = QVBoxLayout()
        log_group = QGroupBox("Attendance Log (This Session)")
        log_layout = QVBoxLayout(log_group)

        self.attendance_list = QListWidget()
        log_layout.addWidget(self.attendance_list)

        right_panel.addWidget(log_group)
        right_panel.addStretch()

        # --- Combine Panels ---
        main_layout.addLayout(left_panel, 2)
        main_layout.addLayout(right_panel, 1)

    def start_attendance(self):
        if self.camera_service.start_camera():
            self.camera_timer.start(30)
            self.btn_start.setEnabled(False)
            self.btn_stop.setEnabled(True)
            self.is_attendance_active = True
        else:
            QMessageBox.warning(self, "Camera Error", "Could not start camera.")

    def stop_attendance(self):
        self.camera_timer.stop()
        self.camera_service.stop_camera()
        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)
        self.is_attendance_active = False
        self.camera_label.setText("Camera preview will appear here")

    def update_camera_feed(self):
        frame = self.camera_service.get_frame()
        if frame is not None:
            # Placeholder for recognition logic
            # TODO: Add face recognition and attendance marking here
            height, width, channel = frame.shape
            bytes_per_line = 3 * width
            q_image = QImage(frame.data, width, height, bytes_per_line, QImage.Format_RGB888)
            self.camera_label.setPixmap(QPixmap.fromImage(q_image).scaled(
                self.camera_label.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
            ))

    def closeEvent(self, event):
        self.stop_attendance()
        event.accept()
