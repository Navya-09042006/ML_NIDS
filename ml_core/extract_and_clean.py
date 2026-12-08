import os
import pandas as pd
import numpy as np
from imblearn.under_sampling import RandomUnderSampler
from imblearn.over_sampling import SMOTE
import warnings
warnings.filterwarnings('ignore')

DATA_DIR = '../data'
OUTPUT_FILE = 'processed_data.csv'

def load_data():
    print("Loading Parquet files...")
    files = [f for f in os.listdir(DATA_DIR) if f.endswith('.parquet')]
    dfs = []
    for f in files:
        print(f"Reading {f}...")
        df = pd.read_parquet(os.path.join(DATA_DIR, f))
        dfs.append(df)
    
    combined_df = pd.concat(dfs, ignore_index=True)
    print(f"Total rows loaded: {len(combined_df)}")
    return combined_df

def clean_data(df):
    print("Cleaning data...")
    # Drop completely empty columns
    df = df.dropna(axis=1, how='all')
    
    # Replace infinite values with NaN
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    
    # Fill or drop NaNs
    df.dropna(inplace=True)
    
    print(f"Rows after cleaning: {len(df)}")
    return df

def balance_data(df, target_col='Label'):
    print("Balancing dataset...")
    if target_col not in df.columns:
        # Sometimes the column is named differently in various versions
        potential_labels = [c for c in df.columns if 'label' in c.lower()]
        if potential_labels:
            target_col = potential_labels[0]
        else:
            raise ValueError("Could not find the Label column.")
    
    y = df[target_col]
    X = df.drop(columns=[target_col])
    
    # Label encoding if not already numeric
    if y.dtype == 'O':
        # Simplify binary classification for the backend first
        y = y.apply(lambda x: 0 if 'benign' in str(x).lower() else 1)
    
    # Since dataset is massive (2.5M+ rows), we undersample the majority (0) 
    # and oversample the minority (1) to a manageable size for training
    print("Undersampling majority...")
    rus = RandomUnderSampler(sampling_strategy=0.5, random_state=42)
    X_res, y_res = rus.fit_resample(X, y)
    
    print("Oversampling minority using SMOTE...")
    smote = SMOTE(sampling_strategy=1.0, random_state=42)
    X_bal, y_bal = smote.fit_resample(X_res, y_res)
    
    balanced_df = pd.DataFrame(X_bal, columns=X.columns)
    balanced_df['Target'] = y_bal
    
    print(f"Balanced dataset shape: {balanced_df.shape}")
    return balanced_df

if __name__ == "__main__":
    df = load_data()
    df = clean_data(df)
    df = balance_data(df)
    
    print("Saving processed data...")
    df.to_csv(OUTPUT_FILE, index=False)
    print("Done!")
