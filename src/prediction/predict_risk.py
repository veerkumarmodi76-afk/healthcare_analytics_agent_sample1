import joblib
import pandas as pd

FEATURES = ["Age", "Premium", "Claims_Count", "Tenure", "Payment_Delay"]


def predict_risk():
    df = pd.read_csv("data/processed/processed_data.csv")

    model = joblib.load("models/xgboost_cost_model.pkl")

    df["Predicted_Claim_Cost"] = model.predict(df[FEATURES])

    output = df[["Policy_ID", "Predicted_Claim_Cost"]]
    output.to_csv("outputs/member_risk_scores.csv", index=False)

    print(output.head())
