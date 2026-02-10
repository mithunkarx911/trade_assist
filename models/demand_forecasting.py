import pandas as pd
import numpy as np
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error
import joblib

# -------------------------
# PATHS
# -------------------------
DATA_PATH = "features/forecast_features.csv"
MODEL_PATH = "models/demand_forecast_model.pkl"

# -------------------------
# LOAD DATA
# -------------------------
df = pd.read_csv(DATA_PATH)

# -------------------------
# FEATURES & TARGET
# -------------------------
feature_cols = [
    "lag_1",
    "lag_2",
    "growth_rate"
]

X = df[feature_cols]
y = df["import_value"]

# -------------------------
# TRAIN / TEST SPLIT (TIME-AWARE)
# -------------------------
split_year = df["year"].quantile(0.8)

train_df = df[df["year"] <= split_year]
test_df = df[df["year"] > split_year]

X_train = train_df[feature_cols]
y_train = train_df["import_value"]

X_test = test_df[feature_cols]
y_test = test_df["import_value"]

# -------------------------
# MODEL
# -------------------------
model = XGBRegressor(
    n_estimators=300,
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
mae = mean_absolute_error(y_test, y_pred)

print(f"MAE: {mae:.2f}")

# -------------------------
# SAVE MODEL
# -------------------------
joblib.dump(model, MODEL_PATH)
print("Demand forecasting model saved")

# -------------------------
# SIMPLE FUTURE FORECAST (NEXT YEAR)
# -------------------------
df["forecast_next_year"] = model.predict(X)

df.to_csv("features/demand_forecast_results.csv", index=False)

print("demand_forecast_results.csv created")
