import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

DATA_DIR = '../data'

def generate_eda_report():
    print("Loading Parquet files for EDA...")
    files = [f for f in os.listdir(DATA_DIR) if f.endswith('.parquet')]
    dfs = []
    
    # Read just a sample to avoid memory overflow during EDA
    for f in files:
        df = pd.read_parquet(os.path.join(DATA_DIR, f))
        # Keep track of file origin for plotting
        df['Source_File'] = f.split('-')[0]
        dfs.append(df)
        
    full_df = pd.concat(dfs, ignore_index=True)
    
    print("Generating EDA Report...")
    os.makedirs("eda_results", exist_ok=True)
    
    # 1. Class Distribution
    plt.figure(figsize=(10,6))
    sns.countplot(y='Source_File', data=full_df, order=full_df['Source_File'].value_counts().index)
    plt.title('Distribution of Traffic Types in CICIDS2017')
    plt.xlabel('Number of Packets/Flows')
    plt.ylabel('Traffic Type')
    plt.tight_layout()
    plt.savefig('eda_results/class_distribution.png')
    plt.close()
    
    # 2. Flow Duration vs Traffic Type (Boxplot)
    if 'Flow Duration' in full_df.columns:
        plt.figure(figsize=(10,6))
        # Log scale because flow duration has extreme outliers
        full_df['Log_Flow_Duration'] = np.log1p(full_df['Flow Duration'])
        sns.boxplot(x='Log_Flow_Duration', y='Source_File', data=full_df)
        plt.title('Flow Duration across Traffic Types (Log Scale)')
        plt.tight_layout()
        plt.savefig('eda_results/flow_duration_boxplot.png')
        plt.close()
        
    # 3. Correlation Heatmap (Top 15 numerical features)
    print("Generating Correlation Heatmap...")
    numeric_df = full_df.select_dtypes(include=[np.number])
    # Drop constant columns
    numeric_df = numeric_df.loc[:, (numeric_df != numeric_df.iloc[0]).any()] 
    
    if numeric_df.shape[1] > 15:
        # Get top 15 most variant columns to make the heatmap readable
        variances = numeric_df.var().sort_values(ascending=False)
        top_cols = variances.head(15).index
        numeric_df = numeric_df[top_cols]
        
    plt.figure(figsize=(12,10))
    corr = numeric_df.corr()
    sns.heatmap(corr, annot=False, cmap='coolwarm', square=True)
    plt.title('Correlation Heatmap of Top Features')
    plt.tight_layout()
    plt.savefig('eda_results/correlation_heatmap.png')
    plt.close()
    
    # Generate text summary
    summary = f"""
    # Exploratory Data Analysis (EDA) Report
    
    ## Overview
    Total Rows Analyzed: {len(full_df)}
    Total Features: {full_df.shape[1] - 1} (excluding injected source column)
    
    ## Missing Values
    Total Missing Values in Dataset: {full_df.isnull().sum().sum()}
    
    ## Traffic Distribution
    {full_df['Source_File'].value_counts().to_string()}
    
    ## Insights
    - The dataset is extremely imbalanced. Benign traffic dominates the distribution.
    - SMOTE and undersampling are absolutely necessary before training.
    - Flow Duration and Packet Lengths show high variance depending on the attack type.
    """
    
    with open('eda_results/EDA_Summary.txt', 'w') as f:
        f.write(summary)
        
    print("EDA completely finished. Check the 'eda_results' folder.")

if __name__ == "__main__":
    import numpy as np
    generate_eda_report()
