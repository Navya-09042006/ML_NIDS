import joblib
import pandas as pd
import numpy as np

print("="*50)
print("  LIVE NIDS MODEL DEMONSTRATION")
print("="*50)

# 1. Load the model
print("\n[+] Loading ensemble_model.pkl into memory...")
model_pipeline = joblib.load('ensemble_model.pkl')
features = model_pipeline['features']
rf = model_pipeline['rf']
xgb = model_pipeline['xgb']
meta = model_pipeline['meta']

print(f"[+] Model loaded! Expecting {len(features)} strict features.")

# 2. To avoid guessing 40 numbers, we pull a real malicious packet from the CSV
print("\n[+] Extracting a raw packet from live_stream_demo.csv...")
df = pd.read_csv('live_stream_demo.csv')

# Grab a random malicious packet (Target == 1)
malicious_packet = df[df['Target'] == 1].sample(1, random_state=np.random.randint(0, 100))

# Filter it down to only the 40 features the AI wants
X_input = malicious_packet[features]

print("\n--- RAW NETWORK PACKET DATA ---")
# Show the professor exactly what values are being passed in
for col in features[:5]: # Just show first 5 so it doesn't flood the terminal
    print(f"  {col}: {X_input[col].values[0]}")
print("  ... (and 35 other network features)")
print("-------------------------------")

print("\n[+] Pushing packet through Level-0 Learners (Random Forest & XGBoost)...")
rf_pred = rf.predict_proba(X_input)[:, 1]
xgb_pred = xgb.predict_proba(X_input)[:, 1]

print(f"  -> Random Forest Confidence: {rf_pred[0]*100:.2f}%")
print(f"  -> XGBoost Confidence:       {xgb_pred[0]*100:.2f}%")

print("\n[+] Pushing results to Level-1 Meta-Learner (Logistic Regression)...")
meta_X = np.column_stack((rf_pred, xgb_pred))
final_prediction = meta.predict(meta_X)[0]
final_confidence = meta.predict_proba(meta_X)[0, 1]

print("\n" + "="*50)
if final_prediction == 1:
    print(f"  🚨 VERDICT: MALICIOUS ATTACK BLOCKED! (Confidence: {final_confidence*100:.2f}%)")
else:
    print(f"  ✅ VERDICT: BENIGN TRAFFIC ALLOWED. (Confidence: {final_confidence*100:.2f}%)")
print("="*50 + "\n")
