import sys
from PyQt5.QtWidgets import QApplication
from ui.login_window import LoginWindow
from ui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    
    # Initialize Login Window
    login_window = LoginWindow()
    
    # Initialize Main Window (hidden initially)
    main_window = MainWindow()

    # Connect login success signal to show main window
    def show_main_window():
        main_window.show()
        # Optionally trigger initial data load
        # main_window.load_history()

    login_window.loginSuccess.connect(show_main_window)
    login_window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()