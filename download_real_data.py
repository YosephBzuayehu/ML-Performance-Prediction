import pandas as pd
import requests
import io
import os

def download_and_prepare_dataset():
    # URL to the famous UCI Student Performance Dataset (Math)
    url = "https://raw.githubusercontent.com/arunk13/MSDA-Assignments/master/IS607Fall2015/Assignment3/student-mat.csv"
    
    print(f"Downloading dataset from: {url}")
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        # Read the CSV (Semicolon separated in original UCI)
        df = pd.read_csv(io.StringIO(response.text), sep=';')
        
        print("Dataset downloaded successfully.")
        
        # Mapping UCI columns to Project requirements
        # absences -> Attendance (Inversely related, let's normalize to 0-100)
        max_abs = df['absences'].max()
        df['Attendance'] = 100 - (df['absences'] / max_abs * 100)
        
        # G1 -> Quiz Score (Original is 0-20)
        df['Quiz_Score'] = df['G1']
        
        # G2 -> Mid Exam (Original is 0-20, let's scale to 0-30 for mid)
        df['Mid_Exam'] = (df['G2'] / 20) * 30
        
        # Assignment Score (We'll generate this based on studytime and G1/G2 to keep it realistic)
        # studytime is 1-4. 
        df['Assignment_Score'] = (df['studytime'] * 3) + (df['G1'] * 0.4)
        df['Assignment_Score'] = df['Assignment_Score'].clip(0, 20)
        
        # G3 -> Final Score (Target)
        # Original is 0-20, scale to 0-100
        df['Final_Score'] = (df['G3'] / 20) * 100
        
        # Select and prepare columns
        final_df = df[['sex', 'age', 'Attendance', 'Quiz_Score', 'Assignment_Score', 'Mid_Exam', 'Final_Score']].copy()
        
        # Rename sex to Gender for clarity
        final_df.rename(columns={'sex': 'Gender', 'age': 'Age'}, inplace=True)
        
        # Handle outliers/zeros in final score
        final_df = final_df[final_df['Final_Score'] > 0]
        
        os.makedirs('data', exist_ok=True)
        final_df.to_csv('data/student_performance.csv', index=False)
        
        print(f"Prepared 'real-world' dataset with {len(final_df)} samples.")
        print("Columns: Gender, Age, Attendance, Quiz_Score, Assignment_Score, Mid_Exam, Final_Score")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    download_and_prepare_dataset()
