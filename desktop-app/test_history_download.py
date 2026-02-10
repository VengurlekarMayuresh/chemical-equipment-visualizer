import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PyQt5.QtWidgets import QApplication
from ui.history_page import HistoryPage

app = QApplication(sys.argv)

try:
    print("Testing History Page downloads...")
    page = HistoryPage()
    page.show()
    
    # Load history
    page.load_history()
    
    print("SUCCESS - History page loaded")
    print("Try clicking a download button to test functionality")
    print("Close window to exit")
    
    sys.exit(app.exec_())
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
