import pandas as pd
import random

random.seed(42)

# ============================================================
# HealSmart AI - Disease/Symptom Matrix
# 1 = symptom included in disease profile
# 0 = symptom not included
# ============================================================

symptoms = [
    "fever",
    "cough",
    "headache",
    "fatigue",
    "sore_throat",
    "runny_nose",
    "body_ache",
    "chills",
    "nausea",
    "vomiting",
    "stomach_pain",
    "diarrhea",
    "skin_rash",
    "itching",
    "joint_pain",
    "muscle_pain",
    "dizziness",
    "shortness_of_breath",
    "chest_pain",
    "abdominal_pain",
    "loss_of_appetite",
    "frequent_urination",
    "burning_urination",
    "back_pain",
    "sneezing",
    "nasal_congestion",
    "weakness",
    "eye_pain",
    "yellow_eyes",
    "dehydration"
]


# ============================================================
# Disease profiles
# ============================================================

disease_profiles = {

    "Common Cold": [
        "fever",
        "cough",
        "headache",
        "fatigue",
        "sore_throat",
        "runny_nose",
        "body_ache",
        "sneezing",
        "nasal_congestion"
    ],

    "Influenza": [
        "fever",
        "cough",
        "headache",
        "fatigue",
        "sore_throat",
        "runny_nose",
        "body_ache",
        "chills",
        "joint_pain",
        "muscle_pain",
        "weakness"
    ],

    "Migraine": [
        "headache",
        "fatigue",
        "nausea",
        "vomiting",
        "dizziness",
        "eye_pain",
        "weakness"
    ],

    "Allergic Rhinitis": [
        "cough",
        "fatigue",
        "sore_throat",
        "runny_nose",
        "itching",
        "sneezing",
        "nasal_congestion"
    ],

    "Sinusitis": [
        "fever",
        "cough",
        "headache",
        "fatigue",
        "sore_throat",
        "runny_nose",
        "dizziness",
        "nasal_congestion",
        "eye_pain",
        "weakness"
    ],

    "Bronchitis": [
        "fever",
        "cough",
        "fatigue",
        "sore_throat",
        "body_ache",
        "shortness_of_breath",
        "chest_pain",
        "weakness"
    ],

    "Pneumonia": [
        "fever",
        "cough",
        "headache",
        "fatigue",
        "sore_throat",
        "body_ache",
        "chills",
        "nausea",
        "muscle_pain",
        "dizziness",
        "shortness_of_breath",
        "chest_pain",
        "weakness"
    ],

    "Gastritis": [
        "fatigue",
        "nausea",
        "vomiting",
        "stomach_pain",
        "dizziness",
        "abdominal_pain",
        "loss_of_appetite",
        "weakness"
    ],

    "Food Poisoning": [
        "fever",
        "headache",
        "fatigue",
        "body_ache",
        "chills",
        "nausea",
        "vomiting",
        "stomach_pain",
        "diarrhea",
        "muscle_pain",
        "dizziness",
        "abdominal_pain",
        "weakness",
        "dehydration"
    ],

    "Dengue": [
        "fever",
        "headache",
        "fatigue",
        "body_ache",
        "chills",
        "nausea",
        "vomiting",
        "skin_rash",
        "joint_pain",
        "muscle_pain",
        "dizziness",
        "loss_of_appetite",
        "weakness",
        "eye_pain"
    ],

    "Malaria": [
        "fever",
        "headache",
        "fatigue",
        "body_ache",
        "chills",
        "nausea",
        "vomiting",
        "muscle_pain",
        "dizziness",
        "loss_of_appetite",
        "weakness"
    ],

    "Urinary Tract Infection": [
        "fever",
        "fatigue",
        "stomach_pain",
        "dizziness",
        "abdominal_pain",
        "frequent_urination",
        "burning_urination",
        "back_pain",
        "weakness"
    ],

    "Chickenpox": [
        "fever",
        "headache",
        "fatigue",
        "skin_rash",
        "itching",
        "loss_of_appetite",
        "weakness"
    ],

    "Gastroenteritis": [
        "fever",
        "headache",
        "fatigue",
        "nausea",
        "vomiting",
        "stomach_pain",
        "diarrhea",
        "abdominal_pain",
        "loss_of_appetite",
        "dizziness",
        "weakness",
        "dehydration"
    ],

    "Viral Fever": [
        "fever",
        "headache",
        "fatigue",
        "body_ache",
        "chills",
        "nausea",
        "joint_pain",
        "muscle_pain",
        "loss_of_appetite",
        "weakness"
    ]
}


# ============================================================
# Generate synthetic cases
# ============================================================

records = []

cases_per_disease = 50

case_number = 1

for disease, profile in disease_profiles.items():

    for i in range(cases_per_disease):

        row = {}

        row["case_id"] = f"HS{case_number:04d}"

        # Start with all symptoms absent
        for symptom in symptoms:
            row[symptom] = 0

        # Add variation to the disease profile.
        # At least 70% of profile symptoms are retained.
        minimum_symptoms = max(1, int(len(profile) * 0.70))

        selected = random.sample(
            profile,
            random.randint(minimum_symptoms, len(profile))
        )

        for symptom in selected:
            row[symptom] = 1

        row["disease"] = disease

        records.append(row)

        case_number += 1


# ============================================================
# Create DataFrame
# ============================================================

columns = ["case_id"] + symptoms + ["disease"]

df = pd.DataFrame(records, columns=columns)


# ============================================================
# Shuffle dataset
# ============================================================

df = df.sample(frac=1, random_state=42).reset_index(drop=True)


# ============================================================
# Save complete dataset
# ============================================================

df.to_csv(
    "HealSmart_Synthetic_Dataset.csv",
    index=False
)


# ============================================================
# Split into training and testing data
# ============================================================

from sklearn.model_selection import train_test_split

train_df, test_df = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["disease"]
)


train_df.to_csv(
    "dataset/HealSmart_Training.csv",
    index=False
)

test_df.to_csv(
    "dataset/HealSmart_Testing.csv",
    index=False
)


# ============================================================
# Information
# ============================================================

print("\n========================================")
print("HealSmart AI Dataset Created")
print("========================================")

print(f"Total records : {len(df)}")
print(f"Training      : {len(train_df)}")
print(f"Testing       : {len(test_df)}")
print(f"Diseases      : {df['disease'].nunique()}")
print(f"Symptoms      : {len(symptoms)}")

print("\nRecords per disease:")
print(df["disease"].value_counts())

print("\nFiles created:")
print("HealSmart_Synthetic_Dataset.csv")
print("dataset/HealSmart_Training.csv")
print("dataset/HealSmart_Testing.csv")