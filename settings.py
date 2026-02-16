"""
Settings window for configuring system options (camera, thresholds, etc.).
Modern, interactive design with save and reset features.
"""

import os
import json
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QSpinBox,
    QPushButton, QFileDialog, QLineEdit, QMessageBox, QSlider, QCheckBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class SettingsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("⚙️ System Settings")
        self.resize(700, 500)
        self.config_file = "settings.json"

        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
                font-family: "Segoe UI";
            }
            QLabel {
                color: #2c3e50;
                font-size: 14px;
                font-weight: 500;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2ecc71, stop:1 #27ae60);
                color: white;
                border-radius: 8px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #58d68d, stop:1 #2ecc71);
            }
            QComboBox, QLineEdit {
                background: white;
                border: 1px solid #bdc3c7;
                border-radius: 6px;
                padding: 6px;
                font-size: 13px;
            }
            QSlider::groove:horizontal {
                height: 6px;
                background: #dcdde1;
                border-radius: 3px;
            }
            QSlider::handle:horizontal {
                background: #3498db;
                border: 1px solid #2980b9;
                width: 14px;
                margin: -5px 0;
                border-radius: 7px;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # --- Title ---
        title = QLabel("🔧 System Configuration")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)

        # ==========================
        #   SETTINGS SECTION
        # ==========================

        # --- Camera selection ---
        camera_layout = QHBoxLayout()
        camera_label = QLabel("Camera Device:")
        self.camera_combo = QComboBox()
        self.camera_combo.addItems(["Default Camera", "External Camera 1", "External Camera 2"])
        camera_layout.addWidget(camera_label)
        camera_layout.addWidget(self.camera_combo)
        main_layout.addLayout(camera_layout)

        # --- Recognition threshold ---
        threshold_layout = QHBoxLayout()
        threshold_label = QLabel("Recognition Confidence Threshold:")
        self.threshold_slider = QSlider(Qt.Horizontal)
        self.threshold_slider.setRange(50, 100)
        self.threshold_slider.setValue(80)
        self.threshold_value_label = QLabel("80%")
        self.threshold_slider.valueChanged.connect(lambda v: self.threshold_value_label.setText(f"{v}%"))
        threshold_layout.addWidget(threshold_label)
        threshold_layout.addWidget(self.threshold_slider)
        threshold_layout.addWidget(self.threshold_value_label)
        main_layout.addLayout(threshold_layout)

        # --- Storage path ---
        path_layout = QHBoxLayout()
        path_label = QLabel("Data Storage Path:")
        self.path_input = QLineEdit()
        self.path_button = QPushButton("📂 Browse")
        self.path_button.clicked.connect(self.choose_folder)
        path_layout.addWidget(path_label)
        path_layout.addWidget(self.path_input)
        path_layout.addWidget(self.path_button)
        main_layout.addLayout(path_layout)

        # --- Theme selection ---
        theme_layout = QHBoxLayout()
        theme_label = QLabel("Theme:")
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Light", "Dark"])
        theme_layout.addWidget(theme_label)
        theme_layout.addWidget(self.theme_combo)
        main_layout.addLayout(theme_layout)

        # --- Notifications ---
        self.notifications_checkbox = QCheckBox("Enable system notifications")
        self.notifications_checkbox.setChecked(True)
        main_layout.addWidget(self.notifications_checkbox)

        # ==========================
        #   ACTION BUTTONS
        # ==========================
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        self.save_button = QPushButton("💾 Save Settings")
        self.reset_button = QPushButton("♻️ Reset Defaults")
        button_layout.addWidget(self.reset_button)
        button_layout.addWidget(self.save_button)
        main_layout.addLayout(button_layout)

        # ==========================
        #   Load Saved Config
        # ==========================
        self.load_settings()

        # --- Connect signals ---
        self.save_button.clicked.connect(self.save_settings)
        self.reset_button.clicked.connect(self.reset_defaults)

    # -----------------------------
    #  Utility and Helper Methods
    # -----------------------------
    def choose_folder(self):
        """Let user pick a folder for saving data."""
        folder = QFileDialog.getExistingDirectory(self, "Select Data Storage Folder")
        if folder:
            self.path_input.setText(folder)

    def load_settings(self):
        """Load settings from a local JSON file."""
        if os.path.exists(self.config_file):
            with open(self.config_file, "r") as f:
                settings = json.load(f)

            self.camera_combo.setCurrentText(settings.get("camera", "Default Camera"))
            self.threshold_slider.setValue(settings.get("threshold", 80))
            self.path_input.setText(settings.get("data_path", ""))
            self.theme_combo.setCurrentText(settings.get("theme", "Light"))
            self.notifications_checkbox.setChecked(settings.get("notifications", True))

    def save_settings(self):
        """Save settings to JSON."""
        settings = {
            "camera": self.camera_combo.currentText(),
            "threshold": self.threshold_slider.value(),
            "data_path": self.path_input.text(),
            "theme": self.theme_combo.currentText(),
            "notifications": self.notifications_checkbox.isChecked()
        }
        with open(self.config_file, "w") as f:
            json.dump(settings, f, indent=4)

        QMessageBox.information(self, "Settings Saved", "✅ Your settings have been saved successfully!")

    def reset_defaults(self):
        """Reset settings to default values."""
        self.camera_combo.setCurrentIndex(0)
        self.threshold_slider.setValue(80)
        self.path_input.clear()
        self.theme_combo.setCurrentIndex(0)
        self.notifications_checkbox.setChecked(True)

        QMessageBox.information(self, "Settings Reset", "Settings restored to default values.")
