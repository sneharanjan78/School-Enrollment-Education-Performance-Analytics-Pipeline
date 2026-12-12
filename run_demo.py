"""
Education Analytics Platform - Demo Script
==========================================
Runs the Pandas Medallion ETL pipeline and PySpark analytics.
"""

import subprocess
import sys
import os
from datetime import datetime

def run_demo():
    print("School Enrollment & Education Performance Analytics Pipeline")
    print("=" * 65)
    print(f"Demo executed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    demo_steps = [
        {"step": 1, "title": "Data Processing Pipeline (Pandas & ETL)",
         "script": "medallion_pandas.py",
         "description": "Medallion Architecture: Bronze, Silver and Gold layers"},
        {"step": 2, "title": "Distributed Analytics (PySpark)",
         "script": "spark_analytics.py",
         "description": "Data processing, Spark SQL, aggregations and window functions"},
    ]

    results = {}
    for demo_step in demo_steps:
        print(f"Step {demo_step['step']}: {demo_step['title']}")
        print(f"Description: {demo_step['description']}")
        print("-" * 50)
        try:
            result = subprocess.run([sys.executable, demo_step['script']],
                                    capture_output=True, text=True, cwd=os.getcwd())
            if result.stdout:
                print(result.stdout)
            if result.returncode == 0:
                results[demo_step['step']] = "Success"
            else:
                print(f"Error: {result.stderr}")
                results[demo_step['step']] = "Failed"
        except Exception as exc:
            print(f"Execution error: {exc}")
            results[demo_step['step']] = "Error"
        print("\n" + "=" * 65 + "\n")

    print("DEMO EXECUTION SUMMARY")
    print("=" * 25)
    for step in demo_steps:
        status = results.get(step['step'], "Not run")
        icon = "[SUCCESS]" if status == "Success" else "[FAILED]"
        print(f"{icon} Step {step['step']}: {step['title']} - {status}")

    successful = sum(status == "Success" for status in results.values())
    print(f"\nDemo Results: {successful}/{len(demo_steps)} components executed successfully")
    if successful == len(demo_steps):
        print("\nProject demonstration completed successfully!")
    else:
        print("\nSome components need attention. Check the errors above.")

    print("\nGenerated Outputs:")
    for directory in ["medallion_architecture", "spark_analytics"]:
        if os.path.exists(directory):
            files = os.listdir(directory)
            print(f"  {directory}/: {len(files)} item(s) created")
        else:
            print(f"  {directory}/: Not created")

if __name__ == "__main__":
    run_demo()
