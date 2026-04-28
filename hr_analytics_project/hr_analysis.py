import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create visual directory
os.makedirs('visuals', exist_ok=True)

def run_hr_analysis():
    print("Starting HR Attrition Analysis...")
    
    # 1. Load Data
    df = pd.read_csv('data/hr_employee_data.csv')
    
    # 2. Executive KPIs
    total_employees = len(df)
    attrition_count = len(df[df['Attrition'] == 'Yes'])
    attrition_rate = (attrition_count / total_employees) * 100
    avg_age = df['Age'].mean()
    avg_salary = df['MonthlyIncome'].mean()
    avg_tenure = df['YearsAtCompany'].mean()
    
    print(f"Overall Employees: {total_employees}")
    print(f"Attrition: {attrition_count}")
    print(f"Attrition Rate: {attrition_rate:.1f}%")
    print(f"Avg Age: {avg_age:.1f}")
    print(f"Avg Salary: ${avg_salary/1000:.1f}K")
    print(f"Years at Company: {avg_tenure:.1f}")
    
    # 3. Visuals (Matching the image)
    
    # A. Attrition by Education (Donut Chart)
    edu_attrition = df[df['Attrition'] == 'Yes']['EducationField'].value_counts()
    plt.figure(figsize=(8, 8))
    plt.pie(edu_attrition, labels=edu_attrition.index, autopct='%1.1f%%', startangle=140, 
            colors=sns.color_palette('pastel'), wedgeprops={'width': 0.4})
    plt.title('Attrition by Education')
    plt.savefig('visuals/attrition_by_education.png')
    plt.close()
    
    # B. Attrition by Age (Bar Chart)
    # Binning ages
    df['AgeGroup'] = pd.cut(df['Age'], bins=[18, 25, 35, 45, 55, 65], labels=['18-25', '26-35', '36-45', '46-55', '55+'])
    age_attrition = df[df['Attrition'] == 'Yes']['AgeGroup'].value_counts().sort_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(x=age_attrition.index, y=age_attrition.values, palette='coolwarm')
    plt.title('Attrition by Age')
    plt.ylabel('Count of Attrition')
    plt.savefig('visuals/attrition_by_age.png')
    plt.close()
    
    # C. Attrition by Salary Slab
    df['SalarySlab'] = pd.cut(df['MonthlyIncome'], bins=[0, 5000, 10000, 15000, 25000], 
                              labels=['Upto 5k', '5k-10k', '10k-15k', '15k+'])
    salary_attrition = df[df['Attrition'] == 'Yes']['SalarySlab'].value_counts().sort_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(x=salary_attrition.values, y=salary_attrition.index, palette='viridis')
    plt.title('Attrition by Salary Slab')
    plt.xlabel('Count of Attrition')
    plt.savefig('visuals/attrition_by_salary.png')
    plt.close()
    
    # D. Attrition by Job Role (Heatmap/Table simulation)
    role_attrition = df[df['Attrition'] == 'Yes']['JobRole'].value_counts().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=role_attrition.values, y=role_attrition.index, palette='magma')
    plt.title('Attrition by Job Role')
    plt.savefig('visuals/attrition_by_role.png')
    plt.close()
    
    print("Analysis complete. Visuals saved to 'visuals/'.")

if __name__ == "__main__":
    run_hr_analysis()
