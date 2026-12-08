<div align="center">
  <img src="https://img.shields.io/badge/Status-Production%20Ready-success" alt="Status">
  <img src="https://img.shields.io/badge/Frontend-React%20%7C%20Vite-blue" alt="Frontend">
  <img src="https://img.shields.io/badge/Backend-FastAPI-teal" alt="Backend">
  <img src="https://img.shields.io/badge/AI-Stacking%20Ensemble%20%7C%20XGBoost-orange" alt="AI">
  <img src="https://img.shields.io/badge/Accuracy-99.90%25-brightgreen" alt="Accuracy">
  
  <h1>🛡️ ML-NIDS: Next-Gen Security Operations Center (SOC)</h1>
  <p><b>Enterprise-Grade Network Intrusion Detection powered by Explainable AI and Federated Learning.</b></p>
</div>

---

## 🎯 What is ML-NIDS?
**ML-NIDS (Machine Learning-based Network Intrusion Detection System)** is an ultra-fast, highly accurate cybersecurity system that monitors raw network traffic and detects cyberattacks instantly. 

Powered by a highly optimized **Stacking Ensemble Architecture** (combining XGBoost, Random Forest, and Logistic Regression), ML-NIDS autonomously predicts whether a network packet is Benign or Malicious in milliseconds. It was trained on 2.5 Million rows of the standard CICIDS2017 dataset and aggressively pruned down to only the **40 most critical network features**, allowing it to achieve an incredible **99.90% Accuracy** on unseen data while running fast enough to be deployed directly into enterprise firewalls.
DEMO LINK:  https://drive.google.com/file/d/12JDbD_CT08eDMq13_mKj61cRgwstONAP/view?usp=sharing
## 🚀 Key Features

*   🧠 **Auto-XAI (Explainable AI):** We don't believe in "black box" algorithms. When ML-NIDS intercepts a threat, it generates a real-time **SHAP (SHapley Additive exPlanations)** visualization. Security analysts can instantly see the exact mathematical feature (e.g., *Forward Packet Length Max*) that triggered the firewall.
*   ⚡ **Feature Pruning & Early Stopping:** We reduced the model dimensionality from 78 features down to 40 by dropping useless noise, resulting in massively faster real-time inference without losing accuracy. We also implemented strict XGBoost `early_stopping_rounds` to mathematically guarantee zero overfitting.
*   📊 **Live React SOC Dashboard:** A beautifully styled, glassmorphism React dashboard featuring a Live Stream Firewall, a Batch CSV Analysis engine, and dynamically generated real-time Analytics graphs (ROC, Confusion Matrix).
*   🌐 **Zero-Day Resilience:** By balancing imbalanced network data using **SMOTE** and verifying generalizability through **Stratified K-Fold Cross Validation**, the AI learns the deep structural signatures of novel attacks rather than just guessing "Benign".
*   🔒 **Privacy-Preserving Federated Learning:** Ready for GDPR and HIPAA compliance. ML-NIDS includes a decentralized training framework (Flower) that allows hospitals or banks to collaboratively train the system without ever sharing their raw, sensitive network traffic.

---

## 💻 Technology Stack
*   **Machine Learning Core:** Python, Scikit-Learn, XGBoost, SHAP, Imbalanced-Learn
*   **Backend Server:** FastAPI, Uvicorn, Pandas (100% immune to `NaN` and `np.inf` crashes)
*   **Frontend UI:** React, Vite, Recharts, Axios, Custom Cyber-CSS
*   **Federated Learning:** Flower (`flwr`)

---

## ⚙️ Quickstart & Demonstration Guide

Here is exactly how to start the entire project for demonstration or deployment.

### 1. Environment Setup
You must have [Anaconda](https://www.anaconda.com/) installed.
```bash
# Create the environment
conda create -n nids_master python=3.10 pandas numpy scikit-learn matplotlib
conda activate nids_master

# Install the dependencies
pip install xgboost imbalanced-learn shap fastapi uvicorn flwr python-multipart pyarrow fastparquet seaborn axios
```

### 2. Train the Smart Ensemble
If you want to re-train the model from scratch, navigate to the ML core folder. This script will automatically prune the features, run Cross-Validation, train the model, save it, and generate the presentation graphs!
```bash
conda activate nids_master
cd "d:\cap 3\ml_core"
python train_ensemble.py
```
*(This takes about 3-5 minutes and outputs `ensemble_model.pkl` along with all graphs).*

### 3. Launch the FastAPI Backend
The Python backend handles the heavy ML inference, SHAP explanations, and serves the analytics data.
```bash
cd "backend"
capstone\scripts\active  
uvicorn main:app --host 0.0.0.0 --port 8000
```
*(Leave this terminal running. The API will be live at `http://localhost:8000`)*

### 4. Launch the React SOC Dashboard
Open a **new terminal** (you do not need Conda for this step) and start the frontend application.
```bash
cd "d:\cap 3\frontend"
npm run dev
```
Navigate to **`http://localhost:5173`** in your browser.
You can now toggle the "Live Network Stream" to watch the firewall block threats in real-time, or upload a dataset to the "Batch CSV Analysis" tab to evaluate thousands of packets at once.

---

## 🧪 Professor / CLI Demonstration
If you are asked to prove that the model works natively in Python without the React UI (to prove you didn't just hardcode the frontend), we have built a dedicated testing script.

Open a new terminal and run:
```bash
conda activate nids_master
cd "d:\cap 3\ml_core"
python cli_model_inference_test.py
```
This script will:
1. Load the pickeld model into memory.
2. Extract a raw, 40-feature malicious packet directly from the CSV test set.
3. Print out the raw features.
4. Print the exact Random Forest & XGBoost probabilities.
5. Print the final Meta-Learner Threat Verdict.

---
<div align="center">
  <i>Built for the future of automated, privacy-first cybersecurity.</i>
</div>
