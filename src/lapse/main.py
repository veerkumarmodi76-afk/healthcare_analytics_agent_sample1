import pandas as pd
from evaluate_lapse_model import evaluate_model
from lapse_analysis import calculate_lapse_rate
from predict_lapse import predict_lapse
from train_lapse_model import train_lapse_model

df = pd.read_csv("data/processed/processed_data.csv")

# 1. Business metric
lapse_rate = calculate_lapse_rate(df)

# 2. Train model
model = train_lapse_model(df)

# 3. Score policies
scores = predict_lapse(model, df)

# 4. Evaluate model
metrics = evaluate_model(model, df)

print("\n===== Lapse Analytics =====")
print(f"Lapse Rate: {lapse_rate:.2%}")

print("\n===== Model Metrics =====")
for k, v in metrics.items():
    print(f"{k}: {v:.4f}")

print("\n===== Sample Predictions =====")
print(scores.head())
