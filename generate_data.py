import pandas as pd
import numpy as np
import os

def generate_data(n_samples=1000):
    np.random.seed(42)
    
    # Generate features
    attendance = np.random.uniform(60, 100, n_samples)
    quiz_score = np.random.uniform(5, 20, n_samples)
    assignment_score = np.random.uniform(5, 20, n_samples)
    mid_exam = np.random.uniform(10, 30, n_samples)
    
    # Target variable: Final Exam Score (0-100)
    # Let's create a linear relationship with some noise
    # Weights: Attendance: 0.1, Quiz: 1.0, Assignment: 1.0, Mid: 1.5
    # Max possible base: 10 + 20 + 20 + 45 = 95
    final_score = (0.1 * attendance + 1.2 * quiz_score + 1.2 * assignment_score + 1.8 * mid_exam)
    final_score += np.random.normal(0, 3, n_samples) # Add noise
    
    # Clip final scores to be within 0-100
    final_score = np.clip(final_score, 0, 100)
    
    df = pd.DataFrame({
        'Attendance': attendance,
        'Quiz_Score': quiz_score,
        'Assignment_Score': assignment_score,
        'Mid_Exam': mid_exam,
        'Final_Score': final_score
    })
    
    # Add some missing values to demonstrate handling them
    for col in df.columns:
        df.loc[df.sample(frac=0.02).index, col] = np.nan
        
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/student_performance.csv', index=False)
    print(f"Dataset generated with {n_samples} samples.")

if __name__ == "__main__":
    generate_data()
