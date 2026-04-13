# Install required libraries (run once if needed)
# pip install faker pandas

from faker import Faker
import pandas as pd
import random

# Initialize Faker
fake = Faker()

# Predefined medical data lists
medical_conditions = [
    "Diabetes", "Hypertension", "Asthma", "Heart Disease",
    "Arthritis", "Depression", "Cancer", "Migraine"
]

medications = [
    "Paracetamol", "Ibuprofen", "Metformin",
    "Amlodipine", "Atorvastatin", "Insulin"
]

allergies = [
    "Peanuts", "Dust", "Pollen", "Milk",
    "Eggs", "Seafood", "None"
]

# Function to generate one patient record
def generate_patient_record(patient_id):
    return {
        "Patient_ID": f"PID{1000 + patient_id}",
        "Name": fake.name(),
        "Date_of_Birth": fake.date_of_birth(minimum_age=0, maximum_age=90),
        "Gender": random.choice(["Male", "Female", "Other"]),
        "Medical_Conditions": ", ".join(random.sample(medical_conditions, k=random.randint(1, 3))),
        "Medications": random.choice(medications),
        "Allergies": random.choice(allergies),
        "Last_Appointment_Date": fake.date_between(start_date='-2y', end_date='today')
    }

# Number of records
num_records = 1000

# Generate dataset
data = [generate_patient_record(i) for i in range(num_records)]

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
file_name = "patient_dataset.csv"
df.to_csv(file_name, index=False)

print(f"Dataset with {num_records} records has been created and saved as '{file_name}'.")

# Preview first 5 rows
print("\nSample Data:")
print(df.head())