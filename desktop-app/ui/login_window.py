from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox, QApplication, QFrame
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QLinearGradient, QColor, QPalette, QBrush
from services.api_client import api_client
from ui.styles import COLORS

class LoginWindow(QWidget):
    # Signal to notify when login is successful
    loginSuccess = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login - Chemical Equipment Visualizer")
        self.setGeometry(300, 300, 420, 500)
        self.setFixedSize(420, 500)

        # Gradient Background
        p = self.palette()
        gradient = QLinearGradient(0, 0, 420, 500)
        gradient.setColorAt(0.0, QColor(COLORS["primary"]))
        gradient.setColorAt(1.0, QColor(COLORS["secondary"]))
        p.setBrush(QPalette.Window, QBrush(gradient))
        self.setPalette(p)

        # Main Layout (Centered Card)
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)
        main_layout.setContentsMargins(40, 40, 40, 40)

        # Card Frame
        self.card = QFrame()
        self.card.setStyleSheet(f"""
            QFrame {{
                background-color: rgba(255, 255, 255, 0.95);
                border-radius: 16px;
            }}
        """)
        # Shadow effect can be added with QGraphicsEffect if needed, mostly style is enough
        
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(30, 40, 30, 40)
        card_layout.setSpacing(15)

        # Title
        title = QLabel("Welcome Back")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {COLORS['primary']}; border: none;")
        card_layout.addWidget(title)

        subtitle = QLabel("Sign in to continue")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet(f"font-size: 14px; color: #666666; margin-bottom: 20px; border: none;")
        card_layout.addWidget(subtitle)

        # Inputs
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")
        self.email_input.setStyleSheet(self.input_style())
        card_layout.addWidget(self.email_input)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet(self.input_style())
        card_layout.addWidget(self.password_input)

        # Login Button
        self.login_btn = QPushButton("Login")
        self.login_btn.setCursor(Qt.PointingHandCursor)
        self.login_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['secondary']};
                color: white;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['primary']};
            }}
        """)
        self.login_btn.clicked.connect(self.handle_login)
        card_layout.addWidget(self.login_btn)

        # Signup Link
        signup_container = QFrame()
        signup_container.setStyleSheet("background: transparent; border: none;")
        signup_layout = QVBoxLayout(signup_container)
        signup_layout.setContentsMargins(0, 10, 0, 0)
        signup_layout.setAlignment(Qt.AlignCenter)
        
        signup_label = QLabel("Don't have an account?")
        signup_label.setAlignment(Qt.AlignCenter)
        signup_label.setStyleSheet("color: #666666; font-size: 13px; background: transparent; border: none;")
        signup_layout.addWidget(signup_label)
        
        self.signup_btn = QPushButton("Create Account")
        self.signup_btn.setCursor(Qt.PointingHandCursor)
        self.signup_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {COLORS['secondary']};
                border: none;
                font-weight: 600;
                font-size: 14px;
                text-decoration: underline;
                padding: 5px;
            }}
            QPushButton:hover {{
                color: {COLORS['primary']};
            }}
        """)
        self.signup_btn.clicked.connect(self.show_signup)
        signup_layout.addWidget(self.signup_btn)
        
        card_layout.addWidget(signup_container)

        # Add card to main layout
        main_layout.addWidget(self.card)

    def input_style(self):
        return f"""
            QLineEdit {{
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
                background-color: white;
                color: #333;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['secondary']};
            }}
        """

    def handle_login(self):
        email = self.email_input.text()
        password = self.password_input.text()

        if not email or not password:
            QMessageBox.warning(self, "Error", "Please enter email and password")
            return

        self.login_btn.setEnabled(False)
        self.login_btn.setText("Logging in...")
        QApplication.processEvents() # Force UI update

        success, error = api_client.login(email, password)

        if success:
            self.loginSuccess.emit()
            self.close()
        else:
            QMessageBox.critical(self, "Login Failed", f"Error: {error}")
            self.login_btn.setEnabled(True)
            self.login_btn.setText("Login")
    
    def show_signup(self):
        """Open signup window"""
        from ui.signup_window import SignupWindow
        self.signup_window = SignupWindow()
        self.signup_window.signupSuccess.connect(self.on_signup_success)
        self.signup_window.show()
        self.close()
    
    def on_signup_success(self):
        """Handle successful signup"""
        self.loginSuccess.emit()
