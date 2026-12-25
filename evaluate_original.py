import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

print("=" * 60)
print("EVALUATING ORIGINAL DATASET")
print("=" * 60)

# Load datasets
train = pd.read_csv("dataset/Training.csv")
test = pd.read_csv("dataset/Testing.csv")

# Remove unwanted columns
train = train.loc[:, ~train.columns.str.contains("^Unnamed")]
test = test.loc[:, ~test.columns.str.contains("^Unnamed")]

# Target column
target = "prognosis"

# Find common feature columns
features = [
    col for col in train.columns
    if col in test.columns and col != target
]

X_train = train[features]
y_train = train[target]

X_test = test[features]
y_test = test[target]

print(f"\nTraining records : {len(X_train)}")
print(f"Testing records  : {len(X_test)}")
print(f"Features         : {len(features)}")
print(f"Diseases         : {y_train.nunique()}")

# Create model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

print("\nTraining Random Forest...")
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(
    y_test, y_pred, average="weighted", zero_division=0
)
recall = recall_score(
    y_test, y_pred, average="weighted", zero_division=0
)
f1 = f1_score(
    y_test, y_pred, average="weighted", zero_division=0
)

print("\n" + "=" * 60)
print("ORIGINAL DATASET RESULTS")
print("=" * 60)

print(f"Accuracy  : {accuracy * 100:.2f}%")
print(f"Precision : {precision * 100:.2f}%")
print(f"Recall    : {recall * 100:.2f}%")
print(f"F1 Score  : {f1 * 100:.2f}%")

print("\n" + "=" * 60)
print("CLASSIFICATION REPORT")
print("=" * 60)

print(classification_report(
    y_test,
    y_pred,
    zero_division=0
))

print("=" * 60)
print("EVALUATION COMPLETE")
print("=" * 60)