import runpy
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Readiness Scoring")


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


readiness = load_or_build_readiness()

if readiness.empty:
    st.warning(
        "No readiness data available. "
        "Run `notebooks/build_database.py` to generate data."
    )
else:
    # Histogram
    fig = px.histogram(
        readiness, x="readiness_score", nbins=20, title="Readiness Score Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    # Scatter: consistency vs readiness
    fig2 = px.scatter(
        readiness,
        x="consistency_score",
        y="readiness_score",
        color="performance_score",
        title="Consistency vs Readiness",
    )
    st.plotly_chart(fig2, use_container_width=True)

    # Top performers
    st.subheader("Top 10 Trainees")
    st.dataframe(readiness.sort_values("readiness_score", ascending=False).head(10))
