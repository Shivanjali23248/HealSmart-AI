def calculate_risk(symptoms, disease):

    score = len(symptoms) * 8

    high_risk = [
        "Heart attack",
        "Stroke",
        "Pneumonia",
        "Tuberculosis",
        "Hepatitis B",
        "Hepatitis C",
        "Malaria",
        "Dengue"
    ]

    moderate_risk = [
        "GERD",
        "Diabetes",
        "Bronchial Asthma",
        "Typhoid",
        "Jaundice"
    ]

    if disease in high_risk:
        score += 35

    elif disease in moderate_risk:
        score += 20

    else:
        score += 10

    score = min(score,100)

    if score < 35:
        level="Low"
        color="#22c55e"

    elif score <70:
        level="Moderate"
        color="#f59e0b"

    else:
        level="High"
        color="#ef4444"

    return score,level,color