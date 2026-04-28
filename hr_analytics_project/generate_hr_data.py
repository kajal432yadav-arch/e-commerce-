import pandas as pd
import numpy as np
import random
import os

def generate_hr_data():
    os.makedirs('data', exist_ok=True)
    
    n_employees = 1470
    
    # Define categories based on your image
    education_fields = ['Life Sciences', 'Medical', 'Marketing', 'Technical Degree', 'Other', 'Human Resources']
    job_roles = ['Sales Representative', 'Sales Executive', 'Research Scientist', 'Research Director', 'Manufacturing Director', 'Manager', 'Laboratory Technician', 'Human Resources', 'Healthcare Representative']
    genders = ['Male', 'Female']
    
    data = []
    for i in range(1, n_employees + 1):
        # 16.2% Attrition rate simulation
        attrition = 'Yes' if random.random() < 0.162 else 'No'
        
        age = random.randint(18, 60)
        gender = random.choice(genders)
        role = random.choice(job_roles)
        education = random.choice(education_fields)
        
        # Monthly Income around 6.5k average
        monthly_income = int(np.random.normal(6500, 2000))
        monthly_income = max(2000, monthly_income) # Minimum salary
        
        years_at_company = random.randint(0, 20)
        
        data.append({
            'EmployeeID': f'EMP-{i:04d}',
            'Age': age,
            'Attrition': attrition,
            'Gender': gender,
            'JobRole': role,
            'EducationField': education,
            'MonthlyIncome': monthly_income,
            'YearsAtCompany': years_at_company
        })
        
    df = pd.DataFrame(data)
    df.to_csv('data/hr_employee_data.csv', index=False)
    print(f"HR Dataset generated successfully: {len(df)} employees.")

if __name__ == "__main__":
    generate_hr_data()
