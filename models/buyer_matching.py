import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# -------------------------
# LOAD BUYER FEATURES
# -------------------------
df = pd.read_csv("features/buyer_features.csv")

# -------------------------
# NORMALIZE NUMERIC FEATURES
# -------------------------
scaler = MinMaxScaler()

numeric_cols = [
    "avg_import_value",
    "total_import_value",
    "years_active",
    "response_rate",
    "company_age"
]

df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

# -------------------------
# BUYER MATCHING FUNCTION
# -------------------------
def match_buyers(
    hs_code: int,
    country: str = None,
    min_score: float = 0.6,
    top_k: int = 10
):
    """
    Match buyers for a given exporter requirement
    """

    filtered = df[df["hs_code"] == hs_code]

    if country:
        filtered = filtered[filtered["country"] == country]

    if filtered.empty:
        return pd.DataFrame()

    # Matching score (weighted similarity)
    filtered["match_score"] = (
        filtered["avg_import_value"] * 0.30 +
        filtered["total_import_value"] * 0.25 +
        filtered["years_active"] * 0.20 +
        filtered["response_rate"] * 0.15 +
        filtered["company_age"] * 0.10
    )

    # Binary match decision
    filtered["is_match"] = filtered["match_score"] >= min_score

    matched = (
        filtered
        .sort_values("match_score", ascending=False)
        .head(top_k)
    )

    return matched[[
        "buyer_id",
        "buyer_name",
        "country",
        "hs_code",
        "match_score",
        "is_match",
        "years_active",
        "response_rate"
    ]]


# -------------------------
# TEST RUN
# -------------------------
if __name__ == "__main__":
    results = match_buyers(
        hs_code=6109,
        country=None,
        min_score=0.6,
        top_k=5
    )

    print("Matched Buyers:\n")
    print(results)
