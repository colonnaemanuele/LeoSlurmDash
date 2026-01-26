import subprocess
from pathlib import Path


def launch():
    # Get the absolute path to app.py relative to this file
    app_path = Path(__file__).parent / "app.py"
    subprocess.run(["streamlit", "run", str(app_path)], check=True)