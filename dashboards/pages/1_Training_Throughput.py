from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Training Throughput Overview")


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
cohorts_path = repo_root / "data" / "raw" / "cohorts.csv"
assignments_path = repo_root / "data" / "raw" / "trainee_cohort_assignment.csv"

if not cohorts_path.exists() or not assignments_path.exists():
    st.error(
        "Required raw CSVs missing. "
        "Run `notebooks/build_database.py` to generate raw or processed data."
    )
    st.stop()

cohorts = pd.read_csv(cohorts_path)
assignments = pd.read_csv(assignments_path)

# Cohort fill rate
fill = assignments.groupby("cohort_id").size().reset_index(name="assigned")
merged = cohorts.merge(fill, on="cohort_id")
merged["fill_rate"] = merged["assigned"] / merged["max_capacity"]

fig = px.bar(
    merged, x="cohort_id", y="fill_rate", color="course_id", title="Cohort Fill Rate"
)
st.plotly_chart(fig, use_container_width=True)

# Monthly cohort starts
cohorts["start_date"] = pd.to_datetime(cohorts["start_date"])
cohorts["month"] = cohorts["start_date"].dt.to_period("M").astype(str)

fig2 = px.line(
    cohorts.groupby("month").size().reset_index(name="count"),
    x="month",
    y="count",
    title="Monthly Cohort Starts",
)
st.plotly_chart(fig2, use_container_width=True)
