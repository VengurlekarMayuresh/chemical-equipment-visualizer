from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox, QApplication, QFrame
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QLinearGradient, QColor, QPalette, QBrush
from services.api_client import api_client
from ui.styles import COLORS

class SignupWindow(QWidget):
    # Signal to notify when signup is successful
    signupSuccess = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sign Up - Chemical Equipment Visualizer")
        self.setGeometry(300, 300, 420, 550)
        self.setFixedSize(420, 550)

        # Gradient Background
        p = self.palette()
        gradient = QLinearGradient(0, 0, 420, 550)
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
        
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(30, 40, 30, 40)
        card_layout.setSpacing(15)

        # Title
        title = QLabel("Create Account")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {COLORS['primary']}; border: none;")
        card_layout.addWidget(title)

        subtitle = QLabel("Start analyzing equipment data")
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

        # Signup Button
        self.signup_btn = QPushButton("Create Account")
        self.signup_btn.setCursor(Qt.PointingHandCursor)
        self.signup_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: white;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: #45a049;
            }}
        """)
        self.signup_btn.clicked.connect(self.handle_signup)
        card_layout.addWidget(self.signup_btn)

        # Login Link
        login_container = QFrame()
        login_container.setStyleSheet("background: transparent; border: none;")
        login_layout = QVBoxLayout(login_container)
        login_layout.setContentsMargins(0, 10, 0, 0)
        login_layout.setAlignment(Qt.AlignCenter)
        
        login_label = QLabel("Already have an account?")
        login_label.setAlignment(Qt.AlignCenter)
        login_label.setStyleSheet("color: #666666; font-size: 13px; background: transparent; border: none;")
        login_layout.addWidget(login_label)
        
        self.login_btn = QPushButton("Login")
        self.login_btn.setCursor(Qt.PointingHandCursor)
        self.login_btn.setStyleSheet(f"""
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
        self.login_btn.clicked.connect(self.show_login)
        login_layout.addWidget(self.login_btn)
        
        card_layout.addWidget(login_container)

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

    def handle_signup(self):
        email = self.email_input.text()
        password = self.password_input.text()

        if not email or not password:
            QMessageBox.warning(self, "Error", "Please enter email and password")
            return

        if len(password) < 6:
            QMessageBox.warning(self, "Error", "Password must be at least 6 characters")
            return

        self.signup_btn.setEnabled(False)
        self.signup_btn.setText("Creating account...")
        QApplication.processEvents()

        success, error = api_client.signup(email, password)

        if success:
            QMessageBox.information(self, "Success", "Account created successfully!")
            self.signupSuccess.emit()
            self.close()
        else:
            QMessageBox.critical(self, "Signup Failed", f"Error: {error}")
            self.signup_btn.setEnabled(True)
            self.signup_btn.setText("Create Account")
    
    def show_login(self):
        """Go back to login window"""
        from ui.login_window import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.loginSuccess.connect(self.on_login_success)
        self.login_window.show()
        self.close()
    
    def on_login_success(self):
        """Handle successful login from signup screen"""
        self.signupSuccess.emit()
