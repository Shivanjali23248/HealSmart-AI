import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

print("Loading dataset...")

train = pd.read_csv("dataset/Training.csv")

# Remove unwanted column if present
train = train.loc[:, ~train.columns.str.contains("^Unnamed")]

X = train.drop("prognosis", axis=1)
y = train["prognosis"]

print("Training AI model...")

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "model.pkl")
joblib.dump(list(X.columns), "features.pkl")

print("Training Complete!")
print("model.pkl saved")
print("features.pkl saved")