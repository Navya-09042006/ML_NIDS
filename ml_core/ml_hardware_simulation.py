import joblib
import pandas as pd

# Import our virtual hardware functions
from hardware_simulation import normal_traffic, attack_detected


# -------------------------------------------------
# 1. Load the trained ML model
# -------------------------------------------------

print("Loading ML model...")

model = joblib.load("ml_core/ensemble_model.pkl")

rf = model["rf"]
xgb = model["xgb"]
meta = model["meta"]
features = model["features"]

print("ML model loaded successfully!")
print(f"Number of features required: {len(features)}")


# -------------------------------------------------
# 2. Load network traffic
# -------------------------------------------------

print("\nLoading network traffic...")

df = pd.read_csv("ml_core/live_stream_demo.csv")

print(f"Traffic records loaded: {len(df)}")


# -------------------------------------------------
# 3. Take ONE traffic record
# -------------------------------------------------

traffic = df.iloc[[0]]

# Keep only the 40 features required by the model
X = traffic[features]


# -------------------------------------------------
# 4. Run the traffic through the ML models
# -------------------------------------------------

rf_probability = rf.predict_proba(X)[:, 1]
xgb_probability = xgb.predict_proba(X)[:, 1]

# Combine Random Forest + XGBoost predictions
meta_input = pd.DataFrame({
    "rf": rf_probability,
    "xgb": xgb_probability
})

prediction = meta.predict(meta_input)[0]


# -------------------------------------------------
# 5. Activate virtual hardware
# -------------------------------------------------

print("\n==============================")
print("NETWORK TRAFFIC DETECTION")
print("==============================")

if prediction == 0:

    print("Prediction: NORMAL")

    # Green LED
    normal_traffic()

else:

    print("Prediction: ATTACK")

    # Red LED + Buzzer
    attack_detected()