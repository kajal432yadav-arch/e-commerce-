import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# Create directory if not exists
os.makedirs('data', exist_ok=True)

# Configuration
num_patients = 2000
start_date = datetime(2024, 1, 1)

# Patient Data Generation
patient_ids = [f'PAT{1000+i}' for i in range(num_patients)]
ages = np.random.randint(1, 95, num_patients)
genders = np.random.choice(['Male', 'Female', 'Other'], num_patients)
blood_types = np.random.choice(['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'], num_patients)
medical_conditions = np.random.choice(['Diabetes', 'Hypertension', 'Asthma', 'Obesity', 'Arthritis', 'Cancer'], num_patients)
dates_of_admission = [start_date + timedelta(days=np.random.randint(0, 100)) for _ in range(num_patients)]
doctors = np.random.choice(['Dr. Sharma', 'Dr. Verma', 'Dr. Singh', 'Dr. Gupta', 'Dr. Reddy'], num_patients)
hospitals = np.random.choice(['City Care', 'Metro Health', 'Sunrise Clinic', 'Wellness Center'], num_patients)
insurance_providers = np.random.choice(['Cigna', 'Blue Cross', 'Aetna', 'UnitedHealth', 'Medicare'], num_patients)
billing_amounts = np.round(np.random.uniform(500, 50000, num_patients), 2)
room_numbers = np.random.randint(101, 500, num_patients)
admission_types = np.random.choice(['Emergency', 'Urgent', 'Elective'], num_patients)
medications = np.random.choice(['Aspirin', 'Ibuprofen', 'Paracetamol', 'Lipitor', 'Metformin'], num_patients)
test_results = np.random.choice(['Normal', 'Abnormal', 'Inconclusive'], num_patients)

# Creating the DataFrame
df = pd.DataFrame({
    'PatientID': patient_ids,
    'Age': ages,
    'Gender': genders,
    'BloodType': blood_types,
    'Condition': medical_conditions,
    'AdmissionDate': [d.strftime('%Y-%m-%d') for d in dates_of_admission],
    'Doctor': doctors,
    'Hospital': hospitals,
    'Insurance': insurance_providers,
    'BillingAmount': billing_amounts,
    'RoomNumber': room_numbers,
    'AdmissionType': admission_types,
    'Medication': medications,
    'TestResult': test_results
})

# Save to CSV
df.to_csv('data/healthcare_data.csv', index=False)

print(f"✅ Success! Generated {num_patients} patient records in 'data/healthcare_data.csv'")
