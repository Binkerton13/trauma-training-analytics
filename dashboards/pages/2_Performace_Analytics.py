from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Performance & Scenario Analytics")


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
assessments_path = repo_root / "data" / "raw" / "assessments.csv"
events_path = repo_root / "data" / "raw" / "training_events.csv"

if not assessments_path.exists() or not events_path.exists():
    st.error(
        "Required raw CSVs missing. "
        "Run `notebooks/build_database.py` to generate raw or processed data."
    )
    st.stop()

assessments = pd.read_csv(assessments_path)
events = pd.read_csv(events_path)

merged = assessments.merge(events, on="event_id")

# Average score by event type
fig = px.box(
    merged, x="event_type", y="score_percent", title="Score Distribution by Event Type"
)
st.plotly_chart(fig, use_container_width=True)

# Critical errors by severity
fig2 = px.histogram(
    merged,
    x="scenario_severity",
    y="critical_errors_count",
    histfunc="avg",
    title="Average Critical Errors by Severity",
)
st.plotly_chart(fig2, use_container_width=True)
