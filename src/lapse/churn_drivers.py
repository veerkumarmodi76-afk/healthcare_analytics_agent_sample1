import pandas as pd

df = pd.read_csv("data/processed/processed_data.csv")

lapsed = df[df["Lapsed"] == 1]

print(
    lapsed[
        [
            "Age",
            "Payment_Delay",
            "Claims_Count",
        ]
    ].mean()
)
