from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, 
    QMessageBox, QHBoxLayout, QScrollArea, QGridLayout, QApplication
)
from PyQt5.QtCore import Qt, pyqtSignal, QThread
from ui.styles import STYLES, COLORS
from ui.components import Card, PageTitle
from ui.hero_section import HeroSection
from ui.file_info_box import FileInfoBox
from services.api_client import api_client
from services.pdf_generator import generate_pdf_from_analysis
from charts.charts import BarChart, TypeWiseAverageChart
from ui.dynamic_analysis_widget import DynamicAnalysisWidget
import tempfile
import os

class DashboardPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 24, 24, 24) # p-6 match
        
        # Scroll Area for Content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.NoFrame)
        main_layout.addWidget(scroll)
        
        content_widget = QWidget()
        self.content_layout = QVBoxLayout(content_widget)
        self.content_layout.setSpacing(24)
        scroll.setWidget(content_widget)

        # 1. Hero Section
        self.hero = HeroSection()
        self.content_layout.addWidget(self.hero)

        # 2. Upload Section
        self.upload_card = Card()
        self.setup_upload_section()
        self.content_layout.addWidget(self.upload_card)
        
        # 3. Analysis Results Section (Hidden initially)
        self.results_container = QWidget()
        self.results_layout = QVBoxLayout(self.results_container)
        self.results_layout.setContentsMargins(0,0,0,0)
        self.results_layout.setSpacing(24)
        self.results_container.setVisible(False)
        self.content_layout.addWidget(self.results_container)
        
        self.content_layout.addStretch()

    def setup_upload_section(self):
        self.upload_card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 2px dashed #D1D5DB; /* border-gray-300 */
                border-radius: 12px;
            }}
            QFrame:hover {{
                background-color: #F9FAFB; /* hover:bg-gray-50 */
                border-color: {COLORS['secondary']};
            }}
        """)
        
        inner = QVBoxLayout()
        inner.setContentsMargins(40, 40, 40, 40)
        inner.setAlignment(Qt.AlignCenter)
        self.upload_card.layout.addLayout(inner)
        
        icon = QLabel("📄")
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet("font-size: 48px; margin-bottom: 16px; border: none; background: transparent;")
        inner.addWidget(icon)
        
        lbl = QLabel("Upload CSV File")
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet(f"font-size: 18px; font-weight: 600; color: #1F2937; border: none; background: transparent;")
        inner.addWidget(lbl)
        
        sub = QLabel("Only .csv files are supported")
        sub.setAlignment(Qt.AlignCenter)
        sub.setStyleSheet(f"font-size: 14px; color: #6B7280; margin-top: 4px; margin-bottom: 24px; border: none; background: transparent;")
        inner.addWidget(sub)
        
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        
        self.upload_btn = QPushButton("Choose File")
        self.upload_btn.setCursor(Qt.PointingHandCursor)
        self.upload_btn.setFixedWidth(160)
        self.upload_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']}; 
                color: white;
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: 500;
                font-size: 14px;
                border: none;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
            }}
        """)
        self.upload_btn.clicked.connect(self.upload_csv)
        btn_layout.addWidget(self.upload_btn)
        
        btn_layout.addStretch()
        inner.addLayout(btn_layout)

    def upload_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv)"
        )

        if not file_path:
            return

        try:
            self.upload_btn.setText("Analyzing...")
            self.upload_btn.setEnabled(False)
            QApplication.processEvents() # Force UI update
            
            response = api_client.upload_csv(file_path)
            # The API returns the full object
            
            self.display_results(response)
            
            # Auto-generate and upload PDF
            if response.get('dataset_id'):
                self.auto_upload_pdf(response)
            
            self.upload_btn.setText("Choose File")
            self.upload_btn.setEnabled(True)

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
            self.upload_btn.setText("Retry Upload")
            self.upload_btn.setEnabled(True)

    def auto_upload_pdf(self, analysis_data):
        """Generate and upload PDF in background"""
        try:
            dataset_id = analysis_data.get('dataset_id')
            if not dataset_id:
                return
            
            # Generate PDF
            pdf_buffer = generate_pdf_from_analysis(analysis_data)
            
            if not pdf_buffer:
                print("Failed to generate PDF")
                return
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                tmp_path = tmp_file.name
                if hasattr(pdf_buffer, 'read'):
                    # BytesIO object
                    tmp_file.write(pdf_buffer.read())
                else:
                    # File path
                    with open(pdf_buffer, 'rb') as src:
                        tmp_file.write(src.read())
            
            # Upload to backend
            api_client.upload_pdf(tmp_path, dataset_id)
            print(f"PDF uploaded successfully for dataset {dataset_id}")
            
            # Clean up temp file
            os.unlink(tmp_path)
            
        except Exception as e:
            print(f"PDF auto-upload failed: {e}")
    
    def download_report(self):
        """Generate and download PDF report"""
        if not hasattr(self, 'current_data') or not self.current_data:
            QMessageBox.warning(self, "No Data", "No analysis data available to generate report")
            return
        
        try:
            # Ask user where to save
            filename, _ = QFileDialog.getSaveFileName(
                self,
                "Save Report",
                "Equipment_Analysis_Report.pdf",
                "PDF Files (*.pdf)"
            )
            
            if not filename:
                return
            
            # Generate PDF
            pdf_buffer = generate_pdf_from_analysis(self.current_data)
            
            if pdf_buffer:
                # Write BytesIO to file
                with open(filename, 'wb') as f:
                    f.write(pdf_buffer.read())
                
                QMessageBox.information(self, "Success", f"Report saved successfully!")
                
                # Open file location
                import subprocess
                subprocess.Popen(f'explorer /select,"{filename}"')
            else:
                QMessageBox.warning(self, "Error", "Failed to generate PDF report")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to generate report:\n{str(e)}")

    def display_results(self, data):
        self.results_container.setVisible(True)
        
        # Clear previous results
        while self.results_layout.count():
            item = self.results_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        # Store current data for download
        self.current_data = data
        
        # 1. File Info Box
        if "file_info" in data:
            self.results_layout.addWidget(FileInfoBox(data["file_info"]))
        
        # 1.5 Download Report Button
        download_btn_container = QWidget()
        download_btn_layout = QHBoxLayout(download_btn_container)
        download_btn_layout.setContentsMargins(0, 12, 0, 12)
        download_btn_layout.addStretch()
        
        download_btn = QPushButton("📥 Download Report")
        download_btn.setCursor(Qt.PointingHandCursor)
        download_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: #0F172A;
                color: white;
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: 500;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: #1E293B;
            }}
        """)
        download_btn.clicked.connect(self.download_report)
        download_btn_layout.addWidget(download_btn)
        
        download_btn_layout.addStretch()
        self.results_layout.addWidget(download_btn_container)

        # 2. Charts Grid
        charts_grid_widget = QWidget()
        charts_grid = QGridLayout(charts_grid_widget)
        charts_grid.setSpacing(24)
        charts_grid.setContentsMargins(0,0,0,0)
        
        
        row = 0
        col = 0
        
        # Type Averages Chart (Full Width)
        if "type_averages" in data:
            card = Card()
            card.addWidget(TypeWiseAverageChart(data["type_averages"]))
            charts_grid.addWidget(card, row, col, 1, 2)  # Span 2 columns for full width
            row += 1
            col = 0
            
        # Dynamic Comparison Chart
        if "equipment_ordered" in data and data["equipment_ordered"]:
             # Move to next row if we have 2 cols already or if we want it to span
             if col > 0:
                 row += 1
                 col = 0
             
             # Use new DynamicAnalysisWidget instead
             dynamic_widget = DynamicAnalysisWidget(data["equipment_ordered"])
             charts_grid.addWidget(dynamic_widget, row, col, 1, 2) # Span full width

        self.results_layout.addWidget(charts_grid_widget)

