import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, r2_score

def train_models():
    # Load dataset
    print("Loading data...")
    df = pd.read_csv('data/student_performance.csv')
    
    # Preprocessing: Map Gender to numeric and handle missing values
    print("Preprocessing data...")
    df['Gender'] = df['Gender'].map({'M': 1, 'F': 0})
    df = df.fillna(df.median())
    
    # Split features and target
    X = df.drop('Final_Score', axis=1)
    y = df['Final_Score']
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Feature Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Initialize models
    models = {
        'LinearRegression': LinearRegression(),
        'RandomForest': RandomForestRegressor(n_estimators=100, random_state=42),
        'XGBoost': XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
    }
    
    best_model = None
    best_r2 = -float('inf')
    best_name = ""
    
    results = []
    
    print("\nTraining and Evaluating Models:")
    for name, model in models.items():
        model.fit(X_train_scaled, y_train)
        predictions = model.predict(X_test_scaled)
        mse = mean_squared_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)
        
        results.append({
            'Model': name,
            'MSE': mse,
            'R2': r2
        })
        
        print(f"{name} - MSE: {mse:.4f}, R2: {r2:.4f}")
        
        if r2 > best_r2:
            best_r2 = r2
            best_model = model
            best_name = name
            
    # Save the best model and scaler
    os.makedirs('models', exist_ok=True)
    joblib.dump(best_model, 'models/best_model.pkl')
    joblib.dump(scaler, 'models/scaler.pkl')
    
    print(f"\nBest Model: {best_name} with R2: {best_r2:.4f}")
    print("Model and scaler saved to 'models/' directory.")
    
    # Save feature importance for the best model if it supports it
    if hasattr(best_model, 'feature_importances_'):
        importances = pd.Series(best_model.feature_importances_, index=X.columns)
        importances.to_csv('models/feature_importances.csv')
        print("Feature importances saved.")

if __name__ == "__main__":
    train_models()
