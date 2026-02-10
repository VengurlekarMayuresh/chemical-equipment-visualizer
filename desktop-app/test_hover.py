import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.dynamic_analysis_widget import DynamicAnalysisWidget

app = QApplication(sys.argv)

try:
    print("Testing hover functionality...")
    dummy_equipment = [
        {"name": "Reactor-Alpha-X1", "type": "Reactor", "flowrate": 150, "pressure": 10, "temperature": 80},
        {"name": "Reactor-Beta-Y2", "type": "Reactor", "flowrate": 155, "pressure": 12, "temperature": 82},
        {"name": "Reactor-Gamma-Z3", "type": "Reactor", "flowrate": 152, "pressure": 11, "temperature": 81},
        {"name": "Pump-Unit-A1", "type": "Pump", "flowrate": 200, "pressure": 5, "temperature": 60},
        {"name": "Pump-Unit-B2", "type": "Pump", "flowrate": 205, "pressure": 6, "temperature": 62},
    ]
    
    window = QMainWindow()
    widget = DynamicAnalysisWidget(dummy_equipment)
    window.setCentralWidget(widget)
    window.setWindowTitle("Hover Test - Move mouse over bars to see tooltips")
    window.setGeometry(100, 100, 900, 700)
    window.show()
    
    print("SUCCESS - Window opened. Test hover functionality by moving mouse over bars.")
    print("Close the window to exit.")
    
    sys.exit(app.exec_())
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
