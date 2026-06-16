def calculate_lapse_rate(df):
    return df["Lapsed"].sum() / len(df)
