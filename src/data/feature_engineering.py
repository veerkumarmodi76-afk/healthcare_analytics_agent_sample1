def create_features(df):
    df["Loss_Ratio"] = df["Claim_Amount"] / df["Premium"]
    return df
