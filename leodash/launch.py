import subprocess


def launch():
    subprocess.run(["streamlit", "run", "leodash/app.py"], check=True)
