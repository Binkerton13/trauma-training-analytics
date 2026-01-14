#!/usr/bin/env python3
"""Container healthcheck: verify Streamlit is responding and readiness CSV exists."""
import sys
import time
from pathlib import Path
from urllib.request import urlopen


def check_http(url: str, timeout: int = 5) -> bool:
    try:
        with urlopen(url, timeout=timeout) as r:
            return r.status == 200
    except Exception:
        return False


def check_file(path: Path) -> bool:
    return path.exists() and path.stat().st_size > 0


def main():
    # Wait a short while for services to come up
    url = "http://127.0.0.1:8501"
    repo_root = Path(__file__).resolve().parents[1]
    csv_path = repo_root / "data" / "processed" / "readiness_scores.csv"

    # Check file
    if not check_file(csv_path):
        print(f"Missing or empty readiness CSV: {csv_path}")
        sys.exit(2)

    # Check HTTP endpoint (retry a few times)
    attempts = 5
    for i in range(attempts):
        if check_http(url, timeout=3):
            print("Streamlit HTTP check passed")
            sys.exit(0)
        time.sleep(2)

    print(f"Streamlit did not respond at {url}")
    sys.exit(1)


if __name__ == "__main__":
    main()
