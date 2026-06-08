import pandas as pd
import numpy as np

def clean_and_encode(df):
    """
    Cleans data, fills missing values, and ensures
    numeric representations for modeling (One-hot encoding).
    """
    df_clean = df.copy()
    
    # Convert categorical data into numerical (One-hot encoding)
    categorical_cols = df_clean.select_dtypes(include=['object', 'category']).columns
    if len(categorical_cols) > 0:
        df_clean = pd.get_dummies(df_clean, columns=categorical_cols)
    
    # Handle missing values: Fill with median
    numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df_clean[col].isnull().any():
            median_val = df_clean[col].median()
            if pd.isnull(median_val):
                median_val = 0.0
            df_clean[col] = df_clean[col].fillna(median_val)
            
    return df_clean
