import pandas as pd
import numpy as np

def initialize_data_engine():
    
    print("🚀 --- DengueWatch AI: System Initializing --- 🚀")
    
    
    features_url = "https://drivendata-public-assets.s3.amazonaws.com/data/44/public/dengue_features_train.csv"
    labels_url = "https://drivendata-public-assets.s3.amazonaws.com/data/44/public/dengue_labels_train.csv"
    
    try:
    
        print("[PROCESS] Downloading Datasets...")
        df_features = pd.read_csv(features_url)
        df_labels = pd.read_csv(labels_url)
        
        
        df = pd.merge(df_features, df_labels, on=['city', 'year', 'weekofyear'])
        
       
        print("[PROCESS] Cleaning & Normalizing Data...")
        
        
        df['city'] = df['city'].map({'iq': 0, 'sj': 1})
        
        
        if 'week_start_date' in df.columns:
            df.drop('week_start_date', axis=1, inplace=True)
            
    
        df.fillna(method='ffill', inplace=True)
        
        
        print("[SUCCESS] Data Pipeline Operational")
        print("=" * 50)
        print(f"Dataset Shape: {df.shape[0]} rows | {df.shape[1]} columns")
        print("-" * 50)
        print(df.head()) 
        print("=" * 50)
        
        return df

    except Exception as e:
        print(f"❌ Initialization Failed: {e}")
        return None

if __name__ == "__main__":
    processed_data = initialize_data_engine()