import pandas as pd
from metrics import frequency, loss_ratio, severity

df = pd.read_csv("data/processed/processed_data.csv")

report = pd.DataFrame(
    {
        "Metric": ["Claim Frequency", "Claim Severity", "Loss Ratio"],
        "Value": [frequency(df), severity(df), loss_ratio(df)],
    }
)

report.to_csv("outputs/portfolio_metrics.csv", index=False)

print(report)
