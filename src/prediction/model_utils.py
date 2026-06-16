import joblib
import pandas as pd

FEATURES = ["Age", "Premium", "Claims_Count", "Tenure", "Payment_Delay"]


def get_feature_importance(model_path="models/xgboost_cost_model.pkl"):
    model = joblib.load(model_path)

    importance = model.feature_importances_

    df = pd.DataFrame({"Feature": FEATURES, "Importance": importance}).sort_values(
        by="Importance", ascending=False
    )

    return df
