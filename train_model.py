import os
import pandas as pd, joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

os.makedirs("models", exist_ok=True)
df = pd.read_csv("data/brick_data.csv").dropna(subset=["Compressive strength (MPa)"])

FEATURES = ["Fly ash (kg/m³)", "GGBS (kg/m³)", "M-sand (kg/m³)",
            "NaOH molarity (M)", "Na₂SiO₃/NaOH ratio",
            "Alkaline liquid/binder ratio", "Curing temp (°C)", "Curing age (days)"]
TARGET = "Compressive strength (MPa)"

X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df[TARGET], test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=300, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print(f"Rows: {len(df)} | R2: {r2_score(y_test, pred):.3f} | MAE: {mean_absolute_error(y_test, pred):.2f} MPa")

synthetic = "Data source" in df.columns and df["Data source"].astype(str).str.contains("SYNTHETIC").any()
joblib.dump({"model": model, "features": FEATURES, "target": TARGET,
             "trained_on": "SYNTHETIC sample data" if synthetic else "user data"},
            "models/strength_model.joblib")
print("Saved models/strength_model.joblib")