import runpy
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Trauma Training Analytics", layout="wide")

st.title("Trauma Training Analytics Dashboard")
st.markdown(
    """
Welcome to the trauma-training analytics dashboard.
Use the sidebar to navigate between:
- Training throughput
- Performance analytics
- Readiness scoring
- Predictive insights
"""
)


def load_or_build_readiness():
    def find_repo_root(start: Path) -> Path:
        for p in [start] + list(start.parents):
            if (
                (p / "requirements.txt").exists()
                or (p / "README.md").exists()
                or (p / ".git").exists()
            ):
                return p
        return start.parents[-1]

    repo_root = find_repo_root(Path(__file__).resolve())
    csv_path = repo_root / "data" / "processed" / "readiness_scores.csv"
    if not csv_path.exists():
        try:
            runpy.run_path(
                str(repo_root / "notebooks" / "build_database.py"), run_name="__main__"
            )
        except Exception as e:
            st.error(f"Failed to generate readiness CSV: {e}")
            return pd.DataFrame()
    try:
        return pd.read_csv(csv_path)
    except Exception as e:
        st.error(f"Failed to read readiness CSV: {e}")
        return pd.DataFrame()


# Load data (auto-generate if missing)
readiness = load_or_build_readiness()

st.subheader("Overall Readiness Distribution")
if readiness.empty:
    st.warning(
        "No readiness data available. "
        "Run `notebooks/build_database.py` to generate data."
    )
else:
    st.bar_chart(readiness["readiness_score"])
