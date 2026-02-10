# Desktop App Styling configuration

COLORS = {
    "primary": "#0F2A44",
    "secondary": "#1F6AA1",
    "accent": "#4CAF50",
    "background": "#F4F7FB",
    "text": "#333333",
    "white": "#FFFFFF",
    "gray": "#E0E0E0",
}

STYLES = {
    "main_window": f"""
        QMainWindow {{
            background-color: {COLORS['background']};
        }}
        QWidget {{
            font-family: 'Segoe UI', sans-serif;
            font-size: 14px;
            color: {COLORS['text']};
        }}
    """,
    
    "sidebar": f"""
        QWidget {{
            background-color: {COLORS['primary']};
            color: {COLORS['white']};
        }}
        QLabel {{
            color: {COLORS['white']};
            font-weight: bold;
            font-size: 18px;
            padding: 20px;
        }}
        QPushButton {{
            background-color: transparent;
            color: {COLORS['white']};
            border: none;
            text-align: left;
            padding: 15px 20px;
            font-size: 15px;
        }}
        QPushButton:hover {{
            background-color: {COLORS['secondary']};
        }}
        QPushButton:checked {{
            background-color: {COLORS['secondary']};
            border-left: 4px solid {COLORS['accent']};
        }}
    """,
    
    "card": f"""
        QFrame {{
            background-color: {COLORS['white']};
            border-radius: 12px;
            border: 1px solid {COLORS['gray']};
        }}
        QLabel {{
            border: none;
        }}
    """,
    
    "primary_button": f"""
        QPushButton {{
            background-color: {COLORS['secondary']};
            color: {COLORS['white']};
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: bold;
        }}
        QPushButton:hover {{
            background-color: #165582;
        }}
    """,
    
    "history_table": f"""
        QTableWidget {{
            background-color: {COLORS['white']};
            border-radius: 8px;
            selection-background-color: {COLORS['background']};
            selection-color: {COLORS['text']};
            border: 1px solid {COLORS['gray']};
        }}
        QHeaderView::section {{
            background-color: {COLORS['background']};
            padding: 8px;
            border: none;
            font-weight: bold;
            color: {COLORS['primary']};
        }}
    """
}
