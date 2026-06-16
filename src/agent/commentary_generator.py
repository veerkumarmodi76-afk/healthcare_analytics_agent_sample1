def generate_commentary(summary):

    text = []

    if summary["loss_ratio"] < 0.8:
        text.append("Portfolio profitability is healthy.")
    else:
        text.append("Portfolio profitability requires attention.")

    text.append(
        f"{summary['high_risk_members']} members show elevated claim cost risk."
    )

    text.append(f"{summary['high_lapse_members']} members are likely to lapse.")

    return "\n".join(text)
