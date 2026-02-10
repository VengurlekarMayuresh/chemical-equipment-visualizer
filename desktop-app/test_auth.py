import sys
from PyQt5.QtWidgets import QApplication
from ui.login_window import LoginWindow

app = QApplication(sys.argv)

try:
    print("Testing Login/Signup navigation...")
    window = LoginWindow()
    window.show()
    
    print("SUCCESS - Login window opened.")
    print("Test the 'Create Account' link to verify signup navigation.")
    print("Close windows to exit.")
    
    sys.exit(app.exec_())
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
