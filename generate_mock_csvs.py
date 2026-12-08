import pandas as pd
import numpy as np
import joblib
import os

model_path = 'ml_core/mock_ensemble_model.pkl'
if not os.path.exists(model_path):
    print("Model not found")
    exit()

pipeline = joblib.load(model_path)
features = pipeline['features']

out_dir = 'data_mock/csv_scenarios'
os.makedirs(out_dir, exist_ok=True)

# Generate 15 files
for i in range(1, 16):
    num_rows = np.random.randint(50, 500)
    
    # We want a mix. Let's create some base data.
    # To get different threat levels, we can just feed random uniform data for attacks,
    # and maybe all zeros or low values for benign (assuming that works).
    
    # Let's say odd 'i' are "attack heavy" (random high values), even 'i' are "benign heavy" (mostly zeros/low values)
    if i % 3 == 0:
        # High threat (DDoS simulation)
        data = np.random.uniform(1000, 10000, size=(num_rows, len(features)))
        filename = f'Scenario_{i:02d}_High_Threat_DDoS.csv'
    elif i % 3 == 1:
        # Low threat (Benign)
        data = np.random.uniform(0, 10, size=(num_rows, len(features)))
        filename = f'Scenario_{i:02d}_Safe_Benign_Traffic.csv'
    else:
        # Mixed/Moderate
        data = np.random.uniform(0, 500, size=(num_rows, len(features)))
        # Make some rows explicitly high
        data[0:int(num_rows*0.2)] = np.random.uniform(5000, 10000, size=(int(num_rows*0.2), len(features)))
        filename = f'Scenario_{i:02d}_Mixed_Traffic_Infiltration.csv'
        
    df = pd.DataFrame(data, columns=features)
    df.to_csv(os.path.join(out_dir, filename), index=False)

print(f"Successfully generated 15 CSV scenarios in {out_dir}")
