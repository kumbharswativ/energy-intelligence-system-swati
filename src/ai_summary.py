def generate_summary(region, projected_value, growth):

    if growth > 20:
        trend = "strong growth"
        recommendation = "high potential for investment"
    elif growth > 5:
        trend = "moderate growth"
        recommendation = "good opportunity with balanced risk"
    elif growth > 0:
        trend = "stable growth"
        recommendation = "low-risk steady investment"
    else:
        trend = "declining or stagnant production"
        recommendation = "higher risk, requires careful evaluation"

    summary = f"""
    **Investment Insight for {region}:**

    The projected production is {projected_value:,.0f} MBBL.

    The region shows {trend} with a growth rate of {growth:.2f}%.

    Based on this trend, it represents {recommendation}.
    """

    return summary