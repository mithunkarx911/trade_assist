import pandas as pd

# -------------------------
# LOAD SCORED BUYER DATA
# -------------------------
df = pd.read_csv("features/buyer_lead_scores.csv")

# -------------------------
# RECOMMENDATION FUNCTION
# -------------------------
def recommend_buyers(
    hs_code: int,
    country: str = None,
    top_k: int = 10
):
    """
    Recommend top buyers for a given HS code (and optional country)
    """

    filtered = df[df["hs_code"] == hs_code]

    if country:
        filtered = filtered[filtered["country"] == country]

    if filtered.empty:
        return pd.DataFrame()

    # Composite recommendation score
    filtered["recommendation_score"] = (
        filtered["lead_score"] * 0.6 +
        filtered["response_rate"] * 100 * 0.2 +
        (filtered["years_active"] / filtered["years_active"].max()) * 100 * 0.2
    )

    ranked = (
        filtered
        .sort_values("recommendation_score", ascending=False)
        .head(top_k)
    )

    return ranked[[
        "buyer_id",
        "buyer_name",
        "country",
        "hs_code",
        "recommendation_score",
        "lead_score",
        "response_rate",
        "years_active"
    ]]


# -------------------------
# TEST RUN (LOCAL)
# -------------------------
if __name__ == "__main__":
    results = recommend_buyers(
        hs_code=6109,
        country=None,
        top_k=5
    )

    print("Top Recommended Buyers:\n")
    print(results)
