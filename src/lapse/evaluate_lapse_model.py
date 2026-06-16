from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
)

FEATURES = [
    "Age",
    "Premium",
    "Claims_Count",
    "Tenure",
    "Payment_Delay",
]


def evaluate_model(model, df):

    X = df[FEATURES]
    y = df["Lapsed"]

    preds = model.predict(X)

    metrics = {
        "Accuracy": accuracy_score(y, preds),
        "Precision": precision_score(y, preds),
        "Recall": recall_score(y, preds),
        "F1": f1_score(y, preds),
    }

    return metrics
