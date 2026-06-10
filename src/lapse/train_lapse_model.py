import joblib
from xgboost import XGBClassifier

FEATURES = [
    "Age",
    "Premium",
    "Claims_Count",
    "Tenure",
    "Payment_Delay",
]


def train_lapse_model(df):

    X = df[FEATURES]
    y = df["Lapsed"]

    model = XGBClassifier(
        n_estimators=100,
        max_depth=4,
        random_state=42,
    )

    model.fit(X, y)

    joblib.dump(
        model,
        "models/xgboost_lapse_model.pkl",
    )

    return model
