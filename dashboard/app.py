import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from agent.main import run_agent

portfolio = pd.read_csv("outputs/portfolio_metrics.csv")

risk = pd.read_csv("outputs/member_risk_scores.csv")

lapse = pd.read_csv("outputs/lapse_risk_scores.csv")

commentary, recommendations = run_agent()

st.title("Healthcare Analytics Agent")

# ======================
# AI INSIGHTS
# ======================

st.header("Executive Commentary")

st.info(commentary)

st.header("Recommendations")

for rec in recommendations:
    st.success(rec)

# ======================
# ANALYTICS
# ======================

st.header("Portfolio Metrics")
st.dataframe(portfolio)

st.header("Claim Cost Predictions")
st.dataframe(risk)

st.header("Lapse Risk")
st.dataframe(lapse)
