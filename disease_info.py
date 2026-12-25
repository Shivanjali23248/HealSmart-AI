import pandas as pd

# Read CSV files
description_df = pd.read_csv("dataset/symptom_Description.csv")
precaution_df = pd.read_csv("dataset/symptom_precaution.csv")

# Clean spaces
description_df["Disease"] = description_df["Disease"].str.strip()
precaution_df["Disease"] = precaution_df["Disease"].str.strip()


# Fix spelling differences
disease_fix = {

    "Osteoarthritis": "Osteoarthristis",
    "Dimorphic hemorrhoids(piles)": "Dimorphic hemmorhoids(piles)",
    "Hypertension": "Hypertension",
    "Diabetes": "Diabetes",
    "Hepatitis A": "hepatitis A",
    "Vertigo (Paroxysmal Positional Vertigo)": "(vertigo) Paroymsal  Positional Vertigo"

}


def fix_name(disease):

    return disease_fix.get(disease, disease)


def get_description(disease):

    disease = fix_name(disease)

    row = description_df[
        description_df["Disease"] == disease
    ]

    if row.empty:
        return "No description available."

    return row.iloc[0]["Description"]


def get_precautions(disease):

    disease = fix_name(disease)

    row = precaution_df[
        precaution_df["Disease"] == disease
    ]

    if row.empty:
        return []

    return [

        row.iloc[0]["Precaution_1"],
        row.iloc[0]["Precaution_2"],
        row.iloc[0]["Precaution_3"],
        row.iloc[0]["Precaution_4"]

    ]