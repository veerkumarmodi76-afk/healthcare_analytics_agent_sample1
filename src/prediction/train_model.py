import joblib
import pandas as pd
from xgboost import XGBRegressor

FEATURES = ["Age", "Premium", "Claims_Count", "Tenure", "Payment_Delay"]


def train_model():
    df = pd.read_csv("data/processed/processed_data.csv")

    X = df[FEATURES]
    y = df["Claim_Amount"]

    model = XGBRegressor(n_estimators=100, max_depth=4, random_state=42)
    model.fit(X, y)

    joblib.dump(model, "models/xgboost_cost_model.pkl")

    print("Model Saved")
    return model
