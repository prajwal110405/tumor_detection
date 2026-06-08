import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from preprocess import clean_and_encode
from model import GenomicCancerModel

def run_training_pipeline():
    print("--- Starting Training Pipeline ---")
    
    # 1. Load the generated mock dataset
    data_path = os.path.join(os.path.dirname(__file__), '../data/mock_training_data.csv')
    if not os.path.exists(data_path):
        print("Mock data not found, generating it now...")
        import generate_mock_data
        generate_mock_data.generate()
        
    df = pd.read_csv(data_path)
    print(f"Loaded dataset with {len(df)} samples.")
    
    # 2. Preprocess features
    # Separate features and target
    y = df['target']
    X = df.drop(columns=['target'])
    
    X_processed = clean_and_encode(X)
    print("Features preprocessed successfully.")
    
    # 3. Train/Test Split (80/20)
    X_train, X_test, y_train, y_test = train_test_split(
        X_processed, y, test_size=0.2, random_state=42
    )
    
    # 4. Train Model
    cancer_model = GenomicCancerModel()
    cancer_model.train(X_train, y_train)
    
    # 5. Evaluate
    print("\n--- Evaluation Metrics ---")
    metrics = cancer_model.evaluate(X_test, y_test)
    print(f"Accuracy:  {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall:    {metrics['recall']:.4f}")
    print(f"ROC AUC:   {metrics['roc_auc']:.4f}")
    
    # 6. Save Model
    cancer_model.save()
    print("\n--- Training Pipeline Complete ---")

if __name__ == '__main__':
    run_training_pipeline()
