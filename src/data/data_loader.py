import pandas as pd


def load_data(path="../data/raw/insurance_data.csv"):
    return pd.read_csv(path)
