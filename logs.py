"""
Logs window for viewing attendance records by date, employee, or department.
Modern design with filtering and export options.
"""

import os
import pandas as pd
from datetime import datetime
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem,
    QLabel, QPushButton, QComboBox, QLineEdit, QDateEdit, QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont


class LogsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("📊 Attendance Logs")
        self.resize(1000, 700)
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f8f9fa, stop:1 #e9ecef);
                font-family: "Segoe UI";
            }
            QLabel {
                font-size: 14px;
                color: #2c3e50;
                font-weight: 500;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3498db, stop:1 #2980b9);
                color: white;
                border-radius: 8px;
                padding: 10px 18px;
                font-size: 13px;
                font-weight: 600;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #5dade2, stop:1 #3498db);
            }
            QTableWidget {
                background: white;
                border: 1px solid #dcdde1;
                border-radius: 8px;
                gridline-color: #dfe6e9;
                font-size: 13px;
            }
            QHeaderView::section {
                background: #3498db;
                color: white;
                padding: 6px;
                border: none;
                font-weight: bold;
            }
            QLineEdit, QComboBox, QDateEdit {
                background: white;
                border: 1px solid #bdc3c7;
                border-radius: 6px;
                padding: 6px;
                font-size: 13px;
            }
        """)

        # --- Main Layout ---
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # --- Title ---
        title = QLabel("📜 Attendance Records")
        title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)

        # --- Filter Bar ---
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(10)

        self.date_filter = QDateEdit()
        self.date_filter.setCalendarPopup(True)
        self.date_filter.setDisplayFormat("yyyy-MM-dd")
        self.date_filter.setDate(QDate.currentDate())

        self.name_filter = QLineEdit()
        self.name_filter.setPlaceholderText("Search by Employee Name")

        self.department_filter = QComboBox()
        self.department_filter.addItems(["All Departments", "IT", "Finance", "HR", "Marketing", "Engineering"])

        self.btn_filter = QPushButton("🔍 Filter")
        self.btn_reset = QPushButton("♻️ Reset")

        filter_layout.addWidget(QLabel("Date:"))
        filter_layout.addWidget(self.date_filter)
        filter_layout.addWidget(QLabel("Name:"))
        filter_layout.addWidget(self.name_filter)
        filter_layout.addWidget(QLabel("Department:"))
        filter_layout.addWidget(self.department_filter)
        filter_layout.addWidget(self.btn_filter)
        filter_layout.addWidget(self.btn_reset)

        main_layout.addLayout(filter_layout)

        # --- Table for Logs ---
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Employee ID", "Name", "Department", "Date", "Status"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setDefaultSectionSize(180)
        self.table.verticalHeader().setVisible(False)
        main_layout.addWidget(self.table, 1)

        # --- Export Buttons ---
        export_layout = QHBoxLayout()
        export_layout.addStretch()
        self.btn_export_pdf = QPushButton("📄 Export to PDF")
        self.btn_export_excel = QPushButton("📊 Export to Excel")
        export_layout.addWidget(self.btn_export_pdf)
        export_layout.addWidget(self.btn_export_excel)
        main_layout.addLayout(export_layout)

        # --- Populate sample data (for testing) ---
        self.load_sample_data()

        # --- Connect actions ---
        self.btn_filter.clicked.connect(self.apply_filter)
        self.btn_reset.clicked.connect(self.reset_filters)
        self.btn_export_pdf.clicked.connect(self.export_pdf)
        self.btn_export_excel.clicked.connect(self.export_excel)

    # -------------------------
    #   Data Handling Section
    # -------------------------
    def load_sample_data(self):
        """Load sample or database data into the table."""
        self.logs_data = [
            {"Employee ID": "E001", "Name": "John Doe", "Department": "IT", "Date": "2025-11-01", "Status": "Present"},
            {"Employee ID": "E002", "Name": "Mary Smith", "Department": "Finance", "Date": "2025-11-01", "Status": "Absent"},
            {"Employee ID": "E003", "Name": "Theophilus Anim", "Department": "Engineering", "Date": "2025-11-01", "Status": "Present"},
            {"Employee ID": "E004", "Name": "Daniel Yeboah", "Department": "HR", "Date": "2025-11-02", "Status": "Late"},
        ]
        self.display_logs(self.logs_data)

    def display_logs(self, data):
        """Display given log data in the table."""
        self.table.setRowCount(len(data))
        for row, entry in enumerate(data):
            for col, key in enumerate(["Employee ID", "Name", "Department", "Date", "Status"]):
                self.table.setItem(row, col, QTableWidgetItem(str(entry[key])))

    def apply_filter(self):
        """Filter logs based on selected criteria."""
        date_val = self.date_filter.date().toString("yyyy-MM-dd")
        name_val = self.name_filter.text().strip().lower()
        dept_val = self.department_filter.currentText()

        filtered = []
        for log in self.logs_data:
            if dept_val != "All Departments" and log["Department"] != dept_val:
                continue
            if name_val and name_val not in log["Name"].lower():
                continue
            if date_val != log["Date"]:
                continue
            filtered.append(log)

        self.display_logs(filtered)

    def reset_filters(self):
        """Reset filters to defaults."""
        self.date_filter.setDate(QDate.currentDate())
        self.name_filter.clear()
        self.department_filter.setCurrentIndex(0)
        self.display_logs(self.logs_data)

    # -------------------------
    #   Export Section
    # -------------------------
    def export_pdf(self):
        """Export table data to a PDF file."""
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet

        file_path, _ = QFileDialog.getSaveFileName(self, "Save as PDF", "", "PDF Files (*.pdf)")
        if not file_path:
            return

        data = [["Employee ID", "Name", "Department", "Date", "Status"]]
        for row in range(self.table.rowCount()):
            row_data = [self.table.item(row, col).text() for col in range(self.table.columnCount())]
            data.append(row_data)

        doc = SimpleDocTemplate(file_path, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = [Paragraph("Attendance Logs", styles["Title"]), Spacer(1, 12)]
        table = Table(data)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#3498db")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        elements.append(table)
        doc.build(elements)

        QMessageBox.information(self, "Export Successful", f"Logs exported successfully to:\n{file_path}")

    def export_excel(self):
        """Export table data to Excel file."""
        file_path, _ = QFileDialog.getSaveFileName(self, "Save as Excel", "", "Excel Files (*.xlsx)")
        if not file_path:
            return

        data = []
        for row in range(self.table.rowCount()):
            data.append({
                "Employee ID": self.table.item(row, 0).text(),
                "Name": self.table.item(row, 1).text(),
                "Department": self.table.item(row, 2).text(),
                "Date": self.table.item(row, 3).text(),
                "Status": self.table.item(row, 4).text(),
            })

        df = pd.DataFrame(data)
        df.to_excel(file_path, index=False)
        QMessageBox.information(self, "Export Successful", f"Logs exported successfully to:\n{file_path}")
