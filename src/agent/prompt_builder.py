import pandas as pd


def build_summary():

    portfolio = pd.read_csv("outputs/portfolio_metrics.csv")

    risk = pd.read_csv("outputs/member_risk_scores.csv")

    lapse = pd.read_csv("outputs/lapse_risk_scores.csv")

    high_risk_members = (risk["Predicted_Claim_Cost"] > 20000).sum()

    high_lapse_members = (lapse["Lapse_Risk"] == "High").sum()

    return {
        "loss_ratio": portfolio.loc[portfolio["Metric"] == "Loss Ratio", "Value"].iloc[
            0
        ],
        "high_risk_members": high_risk_members,
        "high_lapse_members": high_lapse_members,
    }
