from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, 
    QPushButton, QHeaderView, QHBoxLayout, QLabel, QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt
from ui.styles import STYLES, COLORS
from ui.components import PageTitle
from services.api_client import api_client

class HistoryPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header
        header_layout = QHBoxLayout()
        title = PageTitle("History")
        header_layout.addWidget(title)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.setCursor(Qt.PointingHandCursor)
        refresh_btn.setStyleSheet(f"background-color: transparent; color: {COLORS['secondary']}; font-weight: bold;")
        refresh_btn.clicked.connect(self.load_history)
        header_layout.addWidget(refresh_btn)
        
        layout.addLayout(header_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Filename", "Date", "CSV", "PDF"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setStyleSheet(STYLES["history_table"])
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setShowGrid(False)
        layout.addWidget(self.table)
        
    def load_history(self):
        try:
            self.table.setRowCount(0)
            history = api_client.get_history()
            
            for row_idx, item in enumerate(history):
                self.table.insertRow(row_idx)
                
                # Filename
                name_item = QTableWidgetItem(item.get("file_name", "Unknown"))
                name_item.setTextAlignment(Qt.AlignVCenter | Qt.AlignLeft)
                self.table.setItem(row_idx, 0, name_item)
                
                # Date
                date_str = item.get("uploaded_at", "").split("T")[0]
                date_item = QTableWidgetItem(date_str)
                date_item.setTextAlignment(Qt.AlignVCenter | Qt.AlignCenter)
                self.table.setItem(row_idx, 1, date_item)
                
                # Actions Helper
                def create_btn(text, callback):
                    btn = QPushButton(text)
                    btn.setCursor(Qt.PointingHandCursor)
                    btn.setStyleSheet(f"""
                        QPushButton {{
                            color: {COLORS['secondary']};
                            border: 1px solid {COLORS['secondary']};
                            border-radius: 4px;
                            padding: 4px 8px;
                            background-color: transparent;
                        }}
                        QPushButton:hover {{
                            background-color: {COLORS['secondary']};
                            color: {COLORS['white']};
                        }}
                    """)
                    btn.clicked.connect(callback)
                    return btn

                # Buttons
                # Download CSV
                csv_btn = create_btn("Download CSV", lambda checked, i=item: self.download_item(i['id'], 'csv'))
                
                # Download PDF
                pdf_btn = create_btn("Download PDF", lambda checked, i=item: self.download_item(i['id'], 'pdf'))
                
                # Container widgets for centering
                csv_widget = QWidget()
                csv_layout = QHBoxLayout(csv_widget)
                csv_layout.setContentsMargins(0,0,0,0)
                csv_layout.setAlignment(Qt.AlignCenter)
                csv_layout.addWidget(csv_btn)
                
                pdf_widget = QWidget()
                pdf_layout = QHBoxLayout(pdf_widget)
                pdf_layout.setContentsMargins(0,0,0,0)
                pdf_layout.setAlignment(Qt.AlignCenter)
                pdf_layout.addWidget(pdf_btn)

                self.table.setCellWidget(row_idx, 2, csv_widget)
                self.table.setCellWidget(row_idx, 3, pdf_widget)
                
        except Exception as e:
            print(f"History Error: {e}")

    def download_item(self, dataset_id, type_):
        """Download CSV or PDF file"""
        from PyQt5.QtWidgets import QFileDialog, QMessageBox
        import os
        
        try:
            # Ask user where to save
            if type_ == 'csv':
                default_name = f"dataset_{dataset_id}.csv"
                file_filter = "CSV Files (*.csv)"
            else:
                default_name = f"report_{dataset_id}.pdf"
                file_filter = "PDF Files (*.pdf)"
            
            filename, _ = QFileDialog.getSaveFileName(
                self,
                f"Save {type_.upper()}",
                default_name,
                file_filter
            )
            
            if not filename:
                return
            
            # Download from API
            base_url = "http://127.0.0.1:8000/api"
            url = f"{base_url}/download-{type_}/{dataset_id}/"
            
            api_client.download_file(url, filename)
            
            QMessageBox.information(self, "Success", f"{type_.upper()} downloaded successfully!")
            
            # Open file location
            import subprocess
            subprocess.Popen(f'explorer /select,"{filename}"')
            
        except Exception as e:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Download Error", f"Failed to download {type_}:\n{str(e)}")

