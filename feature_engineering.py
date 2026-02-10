import pandas as pd
import numpy as np
import os

# -------------------------
# PATH SETUP
# -------------------------
DATA_DIR = "data"
FEATURE_DIR = "features"

os.makedirs(FEATURE_DIR, exist_ok=True)

# -------------------------
# LOAD DATA
# -------------------------
trade_df = pd.read_csv(f"{DATA_DIR}/trade_data.csv")
buyer_df = pd.read_csv(f"{DATA_DIR}/buyer_data.csv")

# -------------------------
# MARKET-LEVEL FEATURES
# -------------------------
market_features = (
    trade_df
    .groupby(["country", "hs_code"])
    .agg(
        avg_import_value=("import_value", "mean"),
        total_import_value=("import_value", "sum"),
        import_volatility=("import_value", "std"),
        first_year=("year", "min"),
        last_year=("year", "max"),
        years_active=("year", "nunique")
    )
    .reset_index()
)

market_features["import_volatility"] = market_features["import_volatility"].fillna(0)

market_features.to_csv(
    f"{FEATURE_DIR}/market_features.csv",
    index=False
)

# -------------------------
# BUYER-LEVEL FEATURES
# -------------------------
# Rename market years to avoid collision
market_features_renamed = market_features.rename(
    columns={"years_active": "market_years_active"}
)

buyer_features = buyer_df.merge(
    market_features_renamed,
    on=["country", "hs_code"],
    how="left"
)


buyer_features["lead_score_proxy"] = (
    buyer_features["response_rate"] * 0.4 +
    (buyer_features["company_age"] / buyer_features["company_age"].max()) * 0.3 +
    (buyer_features["years_active"] / buyer_features["years_active"].max()) * 0.3
)


buyer_features.fillna(0, inplace=True)

buyer_features.to_csv(
    f"{FEATURE_DIR}/buyer_features.csv",
    index=False
)

# -------------------------
# FORECASTING FEATURES
# -------------------------
forecast_df = trade_df.sort_values(
    ["country", "hs_code", "year"]
)

forecast_df["lag_1"] = forecast_df.groupby(
    ["country", "hs_code"]
)["import_value"].shift(1)

forecast_df["lag_2"] = forecast_df.groupby(
    ["country", "hs_code"]
)["import_value"].shift(2)

forecast_df["growth_rate"] = (
    forecast_df["lag_1"] - forecast_df["lag_2"]
) / forecast_df["lag_2"]

forecast_df.dropna(inplace=True)

forecast_df.to_csv(
    f"{FEATURE_DIR}/forecast_features.csv",
    index=False
)

print("Feature engineering completed successfully")
print("Files created in /features/")
