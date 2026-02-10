from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QFrame
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QPainter, QColor, QFont
import requests

class HeroSection(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(200)
        self.setStyleSheet("border-radius: 12px; background-color: #0F2A44;")
        
        # Layout for text overlay
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignLeft | Qt.AlignBottom)
        layout.setContentsMargins(40, 20, 40, 30)
        
        title = QLabel("Chemical Equipment Visualizer")
        title.setStyleSheet("color: white; font-size: 28px; font-weight: bold; background: transparent;")
        layout.addWidget(title)
        
        subtitle = QLabel("Analyze • Compare • Optimize")
        subtitle.setStyleSheet("color: rgba(255,255,255,0.9); font-size: 16px; background: transparent;")
        layout.addWidget(subtitle)

    def paintEvent(self, event):
        # Custom paint to draw background image if we had one, or gradient
        # For now, just a solid color with rounded corners is handled by stylesheet
        super().paintEvent(event)
