from data.data_loader import load_data
from data.feature_engineering import create_features
from data.preprocessing import preprocess

df = load_data("data/raw/insurance_data.csv")

df = preprocess(df)

df = create_features(df)

df.to_csv("data/processed/processed_data.csv", index=False)

print("Processed data created.")
