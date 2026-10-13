import os
import pandas as pd
import joblib

def generate_retention_campaigns():
    # 1. Get the absolute path of the current directory (src/)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Load the trained machine learning model
    model_path = os.path.join(current_dir, 'gym_churn_model.pkl')
    if not os.path.exists(model_path):
        print("Error: Trained model not found. Please run train_churn_model.py first.")
        return
    
    model = joblib.load(model_path)
    print("Model 'gym_churn_model.pkl' loaded successfully!")
    
    # 3. Load the dataset to evaluate current members
    file_path = os.path.join(current_dir, '..', 'data', 'processed', 'gym_members_cleaned.csv')
    df = pd.read_csv(file_path)
    
    # 4. Select the same features used during training
    features = [
        'workout_frequency_(days/week)', 
        'experience_level', 
        'session_duration_(hours)', 
        'water_intake_(liters)', 
        'weight_(kg)'
    ]
    
    X = df[features]
    
    # 5. Predict churn probabilities for all members
    df['churn_probability'] = model.predict_proba(X)[:, 1]
    
    # 6. Filter members at High Risk (churn probability > 0.5 or 50%)
    high_risk_members = df[df['churn_probability'] > 0.5].copy()
    print(f"\nTotal high-risk members identified for retention campaigns: {len(high_risk_members)}")
    
    # 7. Generate personalized AI marketing messages for all high-risk members
    messages = []
    for index, row in high_risk_members.iterrows():
        # Custom dynamic message based on their specific metrics
        ai_message = (
            f"Hey! We noticed you've been training {row['workout_frequency_(days/week)']} days a week lately. "
            f"We want to help you hit your fitness goals! Drop by this week for a complimentary nutrition "
            f"and hydration coaching session to boost your energy."
        )
        messages.append(ai_message)
    
    # Add the generated messages as a new column to our high-risk DataFrame
    high_risk_members['ai_win_back_message'] = messages
    
    # 8. Save the output campaign list to a CSV file in data/processed/
    output_path = os.path.join(current_dir, '..', 'data', 'processed', 'retention_campaign_list.csv')
    high_risk_members.to_csv(output_path, index=False)
    
    print(f"\nRetention campaign list successfully generated and saved to:\n'{output_path}'")
    
    # 9. Print a small preview of the first 3 campaigns in the console
    print("\n--- Preview of Generated Campaigns ---")
    for index, row in high_risk_members.head(3).iterrows():
        print(f"\n[Member ID / Index: {index}] - Churn Risk: {row['churn_probability'] * 100:.1f}%")
        print(f"User Stats -> Frequency: {row['workout_frequency_(days/week)']} days/week, "
              f"Water Intake: {row['water_intake_(liters)']}L, Weight: {row['weight_(kg)']}kg")
        print(f"AI Message:\n\"{row['ai_win_back_message']}\"")

if __name__ == "__main__":
    generate_retention_campaigns()