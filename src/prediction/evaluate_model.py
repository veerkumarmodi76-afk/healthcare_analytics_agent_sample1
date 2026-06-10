import joblib
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

FEATURES = ["Age", "Premium", "Claims_Count", "Tenure", "Payment_Delay"]


def evaluate_model():
    df = pd.read_csv("data/processed/processed_data.csv")

    X = df[FEATURES]
    y = df["Claim_Amount"]

    model = joblib.load("models/xgboost_cost_model.pkl")
    preds = model.predict(X)

    mae = mean_absolute_error(y, preds)
    rmse = mean_squared_error(y, preds) ** 0.5
    r2 = r2_score(y, preds)

    print("MAE :", mae)
    print("RMSE:", rmse)
    print("R²  :", r2)
