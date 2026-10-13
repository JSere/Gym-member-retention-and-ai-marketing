import os
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

def train_churn_model():
    # Get the absolute path of the current script directory (src/)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Build the absolute path to the CSV file inside data/processed/
    file_path = os.path.join(current_dir, '..', 'data', 'processed', 'gym_members_cleaned.csv')
    
    # 1. Load the cleaned dataset
    df = pd.read_csv(file_path)
    
    # 2. Select features based on previous SQL and EDA insights
    features = [
        'workout_frequency_(days/week)', 
        'experience_level', 
        'session_duration_(hours)', 
        'water_intake_(liters)', 
        'weight_(kg)'
    ]
    target = 'is_churned'
    
    X = df[features]
    y = df[target]
    
    # 3. Split data into training and testing sets (stratified)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 4. Train and tune model using GridSearchCV
    param_grid = {
        'n_estimators': [50, 100, 200],
        'max_depth': [None, 5, 10],
        'min_samples_split': [2, 5]
    }
    
    rf = RandomForestClassifier(random_state=42)
    grid_search = GridSearchCV(estimator=rf, param_grid=param_grid, cv=5, scoring='roc_auc')
    grid_search.fit(X_train, y_train)
    
    best_model = grid_search.best_estimator_
    print(f"Best Hyperparameters Found: {grid_search.best_params_}")
    
    # 5. Evaluate the model performance
    y_pred = best_model.predict(X_test)
    y_prob = best_model.predict_proba(X_test)[:, 1]
    
    print("\n--- Confusion Matrix ---")
    print(confusion_matrix(y_test, y_pred))
    print("\n--- Classification Report ---")
    print(classification_report(y_test, y_pred))
    print(f"ROC-AUC Score: {roc_auc_score(y_test, y_prob):.4f}")
    
    # 6. Save the trained model for the next phase (Task 5)
    # Saves the model inside the project root or src folder
    model_output_path = os.path.join(current_dir, 'gym_churn_model.pkl')
    joblib.dump(best_model, model_output_path)
    print(f"\nModel successfully trained and saved as '{model_output_path}'!")

if __name__ == "__main__":
    train_churn_model()