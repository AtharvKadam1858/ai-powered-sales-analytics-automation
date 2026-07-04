import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

steps = [
    "automation/data_generator.py",
    "automation/data_cleaning.py",
    "automation/data_validation.py",
    "automation/kpi_calculator.py",
    "automation/insight_generator.py",
    "automation/chart_generator.py",
    "automation/excel_report_generator.py",
    "automation/pdf_report_generator.py",
]

print("=" * 70)
print("Starting Analytics Automation Workflow")
print("=" * 70)

for step in steps:
    print(f"\nRunning: {step}")
    subprocess.run(
        [sys.executable, os.path.join(BASE_DIR, step)],
        check=True
    )

print("\n" + "=" * 70)
print("Analytics Automation Workflow Completed Successfully")
print("=" * 70)