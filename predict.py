import joblib
import pandas as pd

# Load trained model
model = joblib.load("model.pkl")

# Load feature names
features = joblib.load("features.pkl")

def predict_disease(selected_symptoms):

    # Create input with all features = 0
    data = {feature: 0 for feature in features}

    # Set selected symptoms = 1
    for symptom in selected_symptoms:
        symptom = symptom.strip()

        if symptom in data:
            data[symptom] = 1

    # Convert to DataFrame
    df = pd.DataFrame([data])

    # Predict disease
    prediction = model.predict(df)[0]

    return prediction