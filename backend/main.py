from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import pandas as pd
import numpy as np
import joblib
import shap
import json
import os

app = FastAPI(
    title="ML-NIDS Core Engine",
    description="Backend for Network Intrusion Detection System",
    version="1.0.0"
)

# Enable CORS for React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = '../ml_core/ensemble_model.pkl'
FALLBACK_MODEL_PATH = '../ml_core/mock_ensemble_model.pkl'

# Global variables for model
model_pipeline = None
shap_explainer = None

@app.on_event("startup")
def load_model():
    global model_pipeline, shap_explainer
    if os.path.exists(MODEL_PATH):
        model_pipeline = joblib.load(MODEL_PATH)
        # Use Random Forest for SHAP to avoid XGBoost 2.x JSON parsing bug
        shap_explainer = shap.TreeExplainer(model_pipeline['rf'])
        print("Real Full-Scale Model loaded successfully.")
    elif os.path.exists(FALLBACK_MODEL_PATH):
        model_pipeline = joblib.load(FALLBACK_MODEL_PATH)
        shap_explainer = shap.TreeExplainer(model_pipeline['rf'])
        print("Mock Model loaded successfully (Real model still training).")
    else:
        print("Warning: Model not found. Please train the model first.")

@app.get("/")
def read_root():
    return {"status": "SOC API is running."}

@app.get("/metrics")
def get_metrics():
    try:
        with open("../ml_core/model_metrics.json", "r") as f:
            return json.load(f)
    except Exception as e:
        return {"error": "Metrics not found"}

@app.post("/predict")
async def predict_batch(file: UploadFile = File(...)):
    if not model_pipeline:
        return {"error": "Model not loaded. Train the model first."}
        
    try:
        df = pd.read_csv(file.file)
        if len(df) == 0:
            return {"error": "The uploaded CSV file is empty."}
    except Exception as e:
        return {"error": f"Invalid CSV file: {str(e)}"}
    
    rf = model_pipeline['rf']
    xgb = model_pipeline['xgb']
    meta = model_pipeline['meta']
    features = model_pipeline['features']
    
    # Ensure columns match
    missing_cols = set(features) - set(df.columns)
    for c in missing_cols:
        df[c] = 0
        
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df = df[features].fillna(0)
    
    # Fill any NaNs
    df.fillna(0, inplace=True)
    
    # Predictions
    rf_pred = rf.predict_proba(df)[:, 1]
    xgb_pred = xgb.predict_proba(df)[:, 1]
    
    meta_X = np.column_stack((rf_pred, xgb_pred))
    final_pred = meta.predict(meta_X)
    final_probs = meta.predict_proba(meta_X)[:, 1]
    
    # Generate SHAP explanations for the first malicious sample (if any)
    shap_summary = None
    malicious_idx = np.where(final_pred == 1)[0]
    
    if len(malicious_idx) > 0 and shap_explainer is not None:
        idx = malicious_idx[0]
        sample = df.iloc[[idx]]
        
        # Explain using Random Forest (avoiding XGBoost JSON bug)
        shap_values = shap_explainer.shap_values(sample)
        
        # Get top 5 contributing features
        # shap_values shape for RF is (n_samples, n_features, n_classes). We want class 1 (Malicious).
        feature_importance = pd.DataFrame({
            'feature': features,
            'importance': np.abs(shap_values[0, :, 1])
        }).sort_values('importance', ascending=False).head(5)
        
        shap_summary = feature_importance.to_dict(orient='records')
        
    results = {
        "total_analyzed": len(df),
        "benign_count": int(np.sum(final_pred == 0)),
        "malicious_count": int(np.sum(final_pred == 1)),
        "average_threat_score": float(np.mean(final_probs)),
        "shap_explanation_sample": shap_summary
    }
    
    return results

@app.get("/metrics")
def get_metrics():
    metrics_path = '../ml_core/model_metrics.json'
    if os.path.exists(metrics_path):
        with open(metrics_path, 'r') as f:
            return json.load(f)
    return {"error": "Metrics not found"}

# Global dataframe for live stream to avoid reading from disk every second
stream_df = None

@app.get("/stream")
def stream_single_packet():
    global stream_df
    if not model_pipeline:
        return {"error": "Model not loaded"}
        
    demo_file = '../ml_core/live_stream_demo.csv'
    if not os.path.exists(demo_file):
        return {"error": "Real demo data not found"}
        
    # Load into memory once to massively improve speed and reduce disk I/O
    if stream_df is None:
        stream_df = pd.read_csv(demo_file)
        
    sample = stream_df.sample(1)
    
    features = model_pipeline['features']
    rf = model_pipeline['rf']
    xgb = model_pipeline['xgb']
    meta = model_pipeline['meta']
    
    # Ensure columns and fix infinity/NaNs to prevent model crashes
    missing_cols = set(features) - set(sample.columns)
    for c in missing_cols:
        sample[c] = 0
        
    sample.replace([np.inf, -np.inf], np.nan, inplace=True)
    sample = sample[features].fillna(0)
    
    rf_pred = rf.predict_proba(sample)[:, 1]
    xgb_pred = xgb.predict_proba(sample)[:, 1]
    
    meta_X = np.column_stack((rf_pred, xgb_pred))
    final_pred = meta.predict(meta_X)[0]
    final_prob = meta.predict_proba(meta_X)[0, 1]
    
    # If malicious, generate SHAP
    shap_summary = None
    if final_pred == 1 and shap_explainer is not None:
        shap_values = shap_explainer.shap_values(sample)
        # shap_values shape for RF is (n_samples, n_features, n_classes). We want class 1 (Malicious).
        feature_importance = pd.DataFrame({
            'feature': features,
            'importance': np.abs(shap_values[0, :, 1])
        }).sort_values('importance', ascending=False).head(5)
        shap_summary = feature_importance.to_dict(orient='records')
        
    # Mock some IP addresses for the live stream visual
    src_ip = f"192.168.1.{np.random.randint(2, 254)}"
    dest_ip = f"{np.random.randint(10, 200)}.{np.random.randint(1, 254)}.{np.random.randint(1, 254)}.{np.random.randint(1, 254)}"
    port = int(np.random.choice([80, 443, 22, 21, 3389, 53]))
    
    return {
        "timestamp": pd.Timestamp.now().strftime("%H:%M:%S"),
        "src_ip": src_ip,
        "dest_ip": dest_ip,
        "port": port,
        "is_malicious": int(final_pred),
        "threat_score": float(final_prob),
        "shap": shap_summary
    }

# Mount static files to serve the generated plots
app.mount("/static", StaticFiles(directory="../ml_core"), name="static")
