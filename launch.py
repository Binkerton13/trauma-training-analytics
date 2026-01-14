import os
import subprocess
import sys


def run():
    # Create venv if missing
    if not os.path.exists("venv"):
        subprocess.run([sys.executable, "-m", "venv", "venv"])

    # Activate venv + install requirements
    if os.name == "nt":
        activate = r"venv\Scripts\activate"
    else:
        activate = "source venv/bin/activate"

    # Install requirements
    subprocess.run(f"{activate} && pip install -r requirements.txt", shell=True)

    # Run Streamlit
    subprocess.run(f"{activate} && streamlit run dashboards/dashboard.py", shell=True)


if __name__ == "__main__":
    run()
