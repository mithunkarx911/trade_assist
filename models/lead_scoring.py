import pandas as pd
import numpy as np
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import joblib
import os

# -------------------------
# PATHS
# -------------------------
FEATURE_PATH = "features/buyer_features.csv"
MODEL_PATH = "models/lead_scoring_model.pkl"

# -------------------------
# LOAD DATA
# -------------------------
df = pd.read_csv(FEATURE_PATH)

# -------------------------
# FEATURES & TARGET
# -------------------------
feature_cols = [
    "response_rate",
    "company_age",
    "years_active",
    "avg_import_value",
    "total_import_value",
    "import_volatility"
]

X = df[feature_cols]
y = df["lead_score_proxy"]   # proxy label (important!)

# -------------------------
# TRAIN-TEST SPLIT
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------
# MODEL
# -------------------------
model = XGBRegressor(
    n_estimators=200,
    max_depth=4,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)

# -------------------------
# TRAIN
# -------------------------
model.fit(X_train, y_train)

# -------------------------
# EVALUATION
# -------------------------
y_pred = model.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print(f"RMSE: {rmse:.4f}")

# -------------------------
# SAVE MODEL
# -------------------------
joblib.dump(model, MODEL_PATH)
print("Lead scoring model saved")

# -------------------------
# SCORE ALL BUYERS
# -------------------------
df["lead_score"] = model.predict(X)

# Normalize scores (0–100)
df["lead_score"] = 100 * (
    (df["lead_score"] - df["lead_score"].min()) /
    (df["lead_score"].max() - df["lead_score"].min())
)

# Rank buyers
df["lead_rank"] = df["lead_score"].rank(
    ascending=False
).astype(int)

# Save scored buyers
df.sort_values("lead_rank", inplace=True)
df.to_csv("features/buyer_lead_scores.csv", index=False)

print("buyer_lead_scores.csv created")
print(df[["buyer_id", "buyer_name", "lead_score", "lead_rank"]].head())
