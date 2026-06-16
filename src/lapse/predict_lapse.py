FEATURES = [
    "Age",
    "Premium",
    "Claims_Count",
    "Tenure",
    "Payment_Delay",
]


def predict_lapse(model, df):

    output = df.copy()

    output["Lapse_Probability"] = model.predict_proba(output[FEATURES])[:, 1]

    output["Lapse_Risk"] = output["Lapse_Probability"].apply(
        lambda x: "High" if x > 0.7 else "Medium" if x > 0.4 else "Low"
    )

    result = output[
        [
            "Policy_ID",
            "Lapse_Probability",
            "Lapse_Risk",
        ]
    ]

    result.to_csv(
        "outputs/lapse_risk_scores.csv",
        index=False,
    )

    return result
