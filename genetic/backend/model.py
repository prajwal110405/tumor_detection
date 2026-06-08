import pickle
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, roc_curve, auc

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'saved_model.pkl')

class GenomicCancerModel:
    def __init__(self):
        # Primary Model: Random Forest Classifier
        self.model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
        
    def train(self, X_train, y_train):
        print("Training Random Forest Classifier...")
        self.model.fit(X_train, y_train)
        print("Training complete.")
        
    def evaluate(self, X_test, y_test):
        y_pred = self.model.predict(X_test)
        y_prob = self.model.predict_proba(X_test)[:, 1]
        
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec = recall_score(y_test, y_pred, zero_division=0)
        cm = confusion_matrix(y_test, y_pred)
        
        fpr, tpr, _ = roc_curve(y_test, y_prob)
        roc_auc = auc(fpr, tpr)
        
        return {
            'accuracy': acc,
            'precision': prec,
            'recall': rec,
            'roc_auc': roc_auc,
            'confusion_matrix': cm.tolist()
        }
        
    def save(self, path=MODEL_PATH):
        with open(path, 'wb') as f:
            pickle.dump(self.model, f)
        print(f"Model saved to {path}")
        
    def load(self, path=MODEL_PATH):
        if not os.path.exists(path):
            raise FileNotFoundError("Model file not found. Please run train.py first.")
        with open(path, 'rb') as f:
            self.model = pickle.load(f)
            
    def predict(self, features_df):
        prediction = self.model.predict(features_df)
        prob = self.model.predict_proba(features_df)
        return prediction[0], prob[0]
