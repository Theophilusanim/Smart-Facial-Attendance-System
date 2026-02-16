import sys
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFrame, QGridLayout, QStatusBar,
    QMessageBox, QSplitter
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPixmap, QImage
from services.camera_service import CameraService
from core.face_recognition import detect_faces
from gui.registration import RegistrationWindow
from gui.attendance import AttendanceWindow
from gui.logs import LogsWindow
from gui.settings import SettingsWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.camera_service = CameraService()
        self.camera_timer = QTimer()
        self.camera_timer.timeout.connect(self.update_camera_feed)

        self.init_ui()
        self.setup_connections()

    def init_ui(self):
        """Initialize responsive fullscreen UI."""
        self.setWindowTitle("Smart Attendance System - Theophilus Anim (BTech 2025)")
        self.showMaximized()  # 🔹 Open in fullscreen mode
        self.setMinimumSize(1200, 700)

        # Style
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                    stop:0 #f8f9fa, stop:1 #e9ecef);
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, 
                    stop:0 #3498db, stop:1 #2980b9);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 14px 18px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, 
                    stop:0 #5dade2, stop:1 #3498db);
            }
            QStatusBar {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                    stop:0 #34495e, stop:1 #2c3e50);
                color: white;
                font-size: 12px;
                padding: 5px;
            }
        """)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Splitter for resizable panels
        splitter = QSplitter(Qt.Horizontal)
        splitter.setChildrenCollapsible(False)
        main_layout.addWidget(splitter)

        # Left navigation panel
        nav_panel = self.create_navigation_panel()
        nav_panel.setMinimumWidth(280)
        splitter.addWidget(nav_panel)

        # Right camera & status panel
        cam_panel = self.create_camera_panel()
        splitter.addWidget(cam_panel)

        # Adjust proportions (30% left, 70% right)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 2)

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("System Ready - Welcome to Smart Attendance System")

    def create_navigation_panel(self):
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Header
        title = QLabel("🎯 Smart Attendance System")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        subtitle = QLabel("By Theophilus Martin Anim - BTech 2025 Project")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setFont(QFont("Segoe UI", 10))
        layout.addWidget(subtitle)

        # Buttons
        self.btn_register = QPushButton("👤 Register Employees")
        self.btn_attendance = QPushButton("📷 Start Attendance")
        self.btn_logs = QPushButton("📊 View Reports")
        self.btn_settings = QPushButton("⚙️ System Settings")

        for btn in [self.btn_register, self.btn_attendance, self.btn_logs, self.btn_settings]:
            btn.setCursor(Qt.PointingHandCursor)
            layout.addWidget(btn)

        layout.addStretch()
        return panel

    def create_camera_panel(self):
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # Header
        header = QLabel("📹 Live Camera Feed")
        header.setFont(QFont("Segoe UI", 16, QFont.Bold))
        layout.addWidget(header, 0)

        # Camera display
        self.camera_label = QLabel("📷 Camera Not Connected\n\nClick 'Start Camera' to begin")
        self.camera_label.setAlignment(Qt.AlignCenter)
        self.camera_label.setStyleSheet("""
            QLabel {
                border: 3px solid #3498db;
                border-radius: 10px;
                background-color: #2c3e50;
                color: white;
                font-size: 16px;
                padding: 20px;
            }
        """)
        layout.addWidget(self.camera_label, 4)  # Stretch factor for responsiveness

        # Camera controls
        btn_layout = QHBoxLayout()
        self.btn_start_camera = QPushButton("🔴 Start Camera")
        self.btn_stop_camera = QPushButton("⏹️ Stop Camera")
        self.btn_stop_camera.setEnabled(False)
        btn_layout.addWidget(self.btn_start_camera)
        btn_layout.addWidget(self.btn_stop_camera)
        layout.addLayout(btn_layout, 0)

        # Status info
        self.lbl_camera_status = QLabel("Camera: Disconnected")
        self.lbl_session_status = QLabel("Session: Inactive")
        self.lbl_students_detected = QLabel("Faces Detected: 0")

        for lbl in [self.lbl_camera_status, self.lbl_session_status, self.lbl_students_detected]:
            lbl.setFont(QFont("Segoe UI", 11))
            layout.addWidget(lbl)

        return panel

    def setup_connections(self):
        self.btn_register.clicked.connect(self.open_registration)
        self.btn_attendance.clicked.connect(self.open_attendance)
        self.btn_logs.clicked.connect(self.open_logs)
        self.btn_settings.clicked.connect(self.open_settings)
        self.btn_start_camera.clicked.connect(self.start_camera)
        self.btn_stop_camera.clicked.connect(self.stop_camera)

    def open_registration(self):
        self.registration_window = RegistrationWindow()
        self.registration_window.show()

    def open_attendance(self):
        self.attendance_window = AttendanceWindow()
        self.attendance_window.show()

    def open_logs(self):
        self.logs_window = LogsWindow()
        self.logs_window.show()

    def open_settings(self):
        self.settings_window = SettingsWindow()
        self.settings_window.show()
    def start_camera(self):
        try:
            if self.camera_service.start_camera():
                self.camera_timer.start(30)
                self.btn_start_camera.setEnabled(False)
                self.btn_stop_camera.setEnabled(True)
                self.lbl_camera_status.setText("Camera: Connected ✅")
                self.status_bar.showMessage("Camera started successfully.")
            else:
                QMessageBox.warning(self, "Camera Error", "Failed to start camera.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def stop_camera(self):
        self.camera_timer.stop()
        self.camera_service.stop_camera()
        self.btn_start_camera.setEnabled(True)
        self.btn_stop_camera.setEnabled(False)
        self.camera_label.setText("📷 Camera Not Connected\n\nClick 'Start Camera' to begin")
        self.lbl_camera_status.setText("Camera: Disconnected ❌")
        self.status_bar.showMessage("Camera stopped.")

    def update_camera_feed(self):
        try:
            frame = self.camera_service.get_frame()
            if frame is not None:
                import cv2
                faces = detect_faces(frame)
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                height, width, ch = frame.shape
                q_img = QImage(frame.data, width, height, 3*width, QImage.Format_RGB888)
                pixmap = QPixmap.fromImage(q_img).scaled(
                    self.camera_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation
                )
                self.camera_label.setPixmap(pixmap)
                self.lbl_students_detected.setText(f"Faces Detected: {len(faces)}")
        except Exception as e:
            print(f"Error updating feed: {e}")

    def closeEvent(self, event):
        self.stop_camera()
        event.accept()


if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
