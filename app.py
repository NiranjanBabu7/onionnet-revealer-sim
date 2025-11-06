# app.py
import os
import sys
import subprocess

# Ensure the "src" folder is in Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

if __name__ == "__main__":
    subprocess.run(["streamlit", "run", "src/visualizer.py"])
