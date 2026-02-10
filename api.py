from fastapi import FastAPI, Query
import pandas as pd
import joblib

from models.recommendation import recommend_buyers
from models.buyer_matching import match_buyers

# -------------------------
# APP INIT
# -------------------------
app = FastAPI(
    title="TradeAssist AI API",
    description="AI-powered buyer intelligence for exporters",
    version="1.0"
)

# -------------------------
# LOAD DATA / MODELS
# -------------------------
buyer_scores_df = pd.read_csv("features/buyer_lead_scores.csv")
forecast_df = pd.read_csv("features/demand_forecast_results.csv")

# -------------------------
# ROOT
# -------------------------
@app.get("/")
def root():
    return {"message": "TradeAssist AI backend is running"}

# -------------------------
# BUYER RECOMMENDATION
# -------------------------
@app.get("/recommend-buyers")
def recommend_buyers_api(
    hs_code: int = Query(...),
    country: str = Query(None),
    top_k: int = 10
):
    result = recommend_buyers(hs_code, country, top_k)
    return result.to_dict(orient="records")

# -------------------------
# BUYER MATCHING
# -------------------------
@app.get("/match-buyers")
def match_buyers_api(
    hs_code: int = Query(...),
    country: str = Query(None),
    min_score: float = 0.6,
    top_k: int = 10
):
    result = match_buyers(hs_code, country, min_score, top_k)
    return result.to_dict(orient="records")

# -------------------------
# LEAD SCORES
# -------------------------
@app.get("/lead-scores")
def lead_scores_api(
    top_k: int = 10
):
    top = buyer_scores_df.sort_values(
        "lead_rank"
    ).head(top_k)

    return top[[
        "buyer_id",
        "buyer_name",
        "country",
        "hs_code",
        "lead_score",
        "lead_rank"
    ]].to_dict(orient="records")

# -------------------------
# DEMAND FORECAST
# -------------------------
@app.get("/demand-forecast")
def demand_forecast_api(
    hs_code: int = Query(...),
    country: str = Query(None)
):
    filtered = forecast_df[forecast_df["hs_code"] == hs_code]

    if country:
        filtered = filtered[filtered["country"] == country]

    return filtered[[
        "year",
        "country",
        "hs_code",
        "import_value",
        "forecast_next_year"
    ]].to_dict(orient="records")
