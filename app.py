import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib

# ── 1. Load data ──────────────────────────────────────────
df = pd.read_csv('Steel_industry_data.csv')

# ── 2. Feature engineering ────────────────────────────────
df['date'] = pd.to_datetime(df['date'], dayfirst=True)
df['hour'] = df['date'].dt.hour
df['month'] = df['date'].dt.month

# Encode categorical columns
df['WeekStatus'] = df['WeekStatus'].map({'Weekday': 0, 'Weekend': 1})
df['Load_Type'] = df['Load_Type'].map({'Light_Load': 0, 'Medium_Load': 1, 'Maximum_Load': 2})
df['Day_of_week'] = df['Day_of_week'].map({
    'Monday': 0, 'Tuesday': 1, 'Wednesday': 2,
    'Thursday': 3, 'Friday': 4, 'Saturday': 5, 'Sunday': 6
})

# ── 3. Define features and target ─────────────────────────
features = [
    'Usage_kWh',
    'Lagging_Current_Reactive.Power_kVarh',
    'Leading_Current_Reactive_Power_kVarh',
    'Lagging_Current_Power_Factor',
    'Leading_Current_Power_Factor',
    'NSM', 'hour', 'month',
    'WeekStatus', 'Day_of_week', 'Load_Type'
]

X = df[features]
y = df['CO2(tCO2)']

# ── 4. Split data ──────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ── 5. Train XGBoost model ────────────────────────────────
print("Training XGBoost model...")
xgb = XGBRegressor(n_estimators=100, random_state=42)
xgb.fit(X_train, y_train)
xgb_preds = xgb.predict(X_test)
xgb_r2 = r2_score(y_test, xgb_preds)
xgb_rmse = np.sqrt(mean_squared_error(y_test, xgb_preds))
print(f"XGBoost  →  R² = {xgb_r2:.4f}  |  RMSE = {xgb_rmse:.4f}")

# ── 6. Train Random Forest model ──────────────────────────
print("Training Random Forest model...")
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)
rf_r2 = r2_score(y_test, rf_preds)
rf_rmse = np.sqrt(mean_squared_error(y_test, rf_preds))
print(f"Random Forest  →  R² = {rf_r2:.4f}  |  RMSE = {rf_rmse:.4f}")

# ── 7. Save the best model ────────────────────────────────
if xgb_r2 >= rf_r2:
    joblib.dump(xgb, 'model.pkl')
    print("\nBest model: XGBoost — saved as model.pkl")
else:
    joblib.dump(rf, 'model.pkl')
    print("\nBest model: Random Forest — saved as model.pkl")

print("\nDone! Model is ready.")