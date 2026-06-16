def frequency(df):
    return df["Claims_Count"].sum() / len(df)


def severity(df):
    return df["Claim_Amount"].sum() / df["Claims_Count"].sum()


def loss_ratio(df):
    return df["Claim_Amount"].sum() / df["Premium"].sum()
