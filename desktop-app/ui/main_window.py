from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QPushButton, 
    QStackedWidget, QLabel, QFrame
)
from PyQt5.QtCore import Qt
from ui.styles import COLORS, STYLES
from ui.dashboard_page import DashboardPage
from ui.history_page import HistoryPage

class Sidebar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(264) # Matches w-64 tailwind (approx 256px, bumped slightly)
        self.setStyleSheet(f"background-color: {COLORS['primary']}; border-right: 1px solid rgba(255,255,255,0.1);")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Logo Area
        logo_container = QFrame()
        logo_container.setFixedHeight(64) # h-16
        logo_container.setStyleSheet("border-bottom: 1px solid rgba(255,255,255,0.1); background-color: transparent;")
        logo_layout = QVBoxLayout(logo_container)
        logo_layout.setAlignment(Qt.AlignCenter)
        
        logo = QLabel("⚗️ ChemViz")
        logo.setStyleSheet(f"color: white; font-size: 20px; font-weight: bold; font-family: 'Segoe UI', sans-serif;")
        logo_layout.addWidget(logo)
        
        layout.addWidget(logo_container)
        
        # Navigation
        self.nav_layout = QVBoxLayout()
        self.nav_layout.setSpacing(8) # space-y-2
        self.nav_layout.setContentsMargins(16, 24, 16, 24) # px-4 py-6
        layout.addLayout(self.nav_layout)
        
        layout.addStretch()
        
        # Footer
        footer = QLabel("v1.0.0")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: rgba(255,255,255,0.4); font-size: 12px; padding: 20px;")
        layout.addWidget(footer)
        
    def add_nav_button(self, text, icon, callback):
        btn = QPushButton(f"  {icon}    {text}")
        btn.setCheckable(True)
        btn.clicked.connect(callback)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFixedHeight(48) # px-4 py-3 roughly
        btn.setStyleSheet(f"""
            QPushButton {{
                color: #D1D5DB; /* text-gray-300 */
                background-color: transparent;
                border: none;
                text-align: left;
                padding-left: 16px;
                font-size: 14px;
                font-weight: 500;
                border-radius: 8px;
            }}
            QPushButton:hover {{
                background-color: rgba(15, 42, 68, 0.6); /* hover:bg-primary/60 (darker) */
                color: white;
            }}
            QPushButton:checked {{
                background-color: {COLORS['secondary']};
                color: white;
            }}
        """)
        self.nav_layout.addWidget(btn)
        return btn

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Equipment Visualizer")
        self.setGeometry(100, 100, 1200, 800)
        self.setStyleSheet(STYLES["main_window"])

        # Main Layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.main_layout.addWidget(self.sidebar)
        
        # Content Area
        self.content_area = QStackedWidget()
        self.main_layout.addWidget(self.content_area)
        
        # Pages
        self.dashboard_page = DashboardPage()
        self.history_page = HistoryPage()
        
        self.content_area.addWidget(self.dashboard_page)
        self.content_area.addWidget(self.history_page)
        
        # Setup Navigation
        self.nav_buttons = []
        self.nav_buttons.append(self.sidebar.add_nav_button("Dashboard", "📊", lambda: self.switch_page(0)))
        self.nav_buttons.append(self.sidebar.add_nav_button("History", "📂", lambda: self.switch_page(1)))
        
        # Select first page
        self.nav_buttons[0].setChecked(True)
        
    def switch_page(self, index):
        self.content_area.setCurrentIndex(index)
        
        # Update button states
        for i, btn in enumerate(self.nav_buttons):
            btn.setChecked(i == index)
            
        # Refresh history if selected
        if index == 1:
            self.history_page.load_history()