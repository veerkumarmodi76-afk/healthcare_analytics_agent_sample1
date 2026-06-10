def generate_recommendations(summary):

    recommendations = []

    if summary["high_risk_members"] > 10:
        recommendations.append("Review pricing for high-risk members.")

    if summary["high_lapse_members"] > 5:
        recommendations.append("Launch retention campaign.")

    return recommendations
