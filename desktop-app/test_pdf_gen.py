import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services.pdf_generator import generate_pdf_from_analysis

# Test data
test_data = {
    "equipment_ordered": [
        {"name": "Reactor-1", "type": "Reactor", "flowrate": 150.5, "pressure": 10.2, "temperature": 80.1},
        {"name": "Reactor-2", "type": "Reactor", "flowrate": 155.3, "pressure": 12.5, "temperature": 82.7},
        {"name": "Pump-1", "type": "Pump", "flowrate": 200.1, "pressure": 5.0, "temperature": 60.3},
        {"name": "Pump-2", "type": "Pump", "flowrate": 205.8, "pressure": 6.2, "temperature": 62.1},
    ]
}

try:
    print("Testing PDF generation...")
    pdf_buffer = generate_pdf_from_analysis(test_data)
    
    if pdf_buffer:
        # Save to test file
        with open("test_report.pdf", "wb") as f:
            f.write(pdf_buffer.read())
        print("SUCCESS - PDF generated and saved to test_report.pdf")
    else:
        print("ERROR - PDF generation returned None")
        
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
