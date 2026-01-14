from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Predictive Insights")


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
fi_path = repo_root / "data" / "processed" / "model_feature_importance.csv"
pred_path = repo_root / "data" / "processed" / "model_predictions.csv"

if not fi_path.exists() or not pred_path.exists():
    st.warning(
        "Model output CSVs not found in data/processed. "
        "Run the predictive notebooks to generate them."
    )
    st.stop()

feature_importance = pd.read_csv(fi_path)
predictions = pd.read_csv(pred_path)

# Feature importance
fig = px.bar(
    feature_importance,
    x="importance",
    y="feature",
    orientation="h",
    title="Feature Importance",
)
st.plotly_chart(fig, use_container_width=True)

# Predicted vs actual
fig2 = px.scatter(
    predictions, x="actual", y="predicted", title="Predicted vs Actual Readiness"
)
st.plotly_chart(fig2, use_container_width=True)
