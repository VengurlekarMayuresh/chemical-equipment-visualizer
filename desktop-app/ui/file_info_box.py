from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout, QGraphicsDropShadowEffect
)
from PyQt5.QtCore import Qt
from ui.styles import COLORS
from ui.components import FlowLayout

class StatCard(QFrame):
    def __init__(self, title, value):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: #F9FAFB; /* bg-gray-50 */
                border-radius: 8px;
                padding: 16px;
                border: 1px solid #F3F4F6; /* Optional border for definition */
            }}
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(4)
        
        t = QLabel(title)
        t.setStyleSheet("color: #6B7280; font-size: 12px; font-weight: 500; border: none; background: transparent;")
        layout.addWidget(t)
        
        v = QLabel(str(value))
        v.setStyleSheet("color: #1F2937; font-size: 20px; font-weight: 600; border: none; background: transparent;")
        layout.addWidget(v)

class FileInfoBox(QFrame):
    def __init__(self, file_info):
        super().__init__()
        
        # Main Card Styling
        self.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 12px;
                border: 1px solid #E5E7EB;
            }}
        """)
        
        # Shadow Effect
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(Qt.black) # Will adjust opacity via alpha channel if needed, or rely on Qt's default
        # Qt shadow color doesn't support alpha in setShadowColor directly easily without QColor, 
        # but let's stick to simple first or basic opacity. 
        # Actually, let's use a lighter shadow color for web-like feel.
        from PyQt5.QtGui import QColor
        shadow.setColor(QColor(0, 0, 0, 20)) # 20/255 opacity
        self.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(24) # space-y-6 (24px)
        
        # Header
        title = QLabel("Dataset Overview")
        title.setStyleSheet(f"color: {COLORS['primary']}; font-size: 18px; font-weight: 600; border: none; background: transparent;")
        layout.addWidget(title)
        
        # Stats Grid
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(16)
        
        stats_layout.addWidget(StatCard("Total Rows", file_info.get("total_rows", 0)))
        stats_layout.addWidget(StatCard("Total Columns", file_info.get("total_columns", 0)))
        stats_layout.addWidget(StatCard("Equipment Types", len(file_info.get("equipment_types", []))))
        
        layout.addLayout(stats_layout)
        
        # Type Counts Section
        type_section = QWidget()
        type_section.setStyleSheet("background: transparent; border: none;")
        type_layout = QVBoxLayout(type_section)
        type_layout.setContentsMargins(0, 0, 0, 0)
        type_layout.setSpacing(8)
        
        sub = QLabel("Equipment Type Distribution")
        sub.setStyleSheet("color: #374151; font-size: 14px; font-weight: 500; border: none; background: transparent;")
        type_layout.addWidget(sub)
        
        # Flow Layout for Pills
        pills_container = QWidget()
        pills_container.setStyleSheet("background: transparent; border: none;")
        pills_layout = FlowLayout(pills_container, margin=0, spacing=12)
        
        for type_, count in file_info.get("equipment_type_counts", {}).items():
            pill = QLabel(f"{type_}: {count}")
            pill.setStyleSheet("""
                background-color: #F3F4F6; /* bg-gray-100 */
                color: #374151;
                padding: 8px 12px;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 500;
                border: none;
            """)
            pills_layout.addWidget(pill)
            
        type_layout.addWidget(pills_container)
        layout.addWidget(type_section)
