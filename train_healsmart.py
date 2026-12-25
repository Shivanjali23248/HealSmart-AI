import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# ============================================================
# 1. Load HealSmart training and testing datasets
# ============================================================

print("Loading HealSmart datasets...")

train = pd.read_csv("dataset/HealSmart_Training.csv")
test = pd.read_csv("dataset/HealSmart_Testing.csv")


# Remove accidental unnamed columns if present
train = train.loc[:, ~train.columns.str.contains("^Unnamed")]
test = test.loc[:, ~test.columns.str.contains("^Unnamed")]


print("Training records:", len(train))
print("Testing records :", len(test))


# ============================================================
# 2. Separate features and target
# ============================================================

# case_id is only an identifier.
# It must NOT be used as an ML feature.

X_train = train.drop(
    columns=["case_id", "disease"]
)

y_train = train["disease"]


X_test = test.drop(
    columns=["case_id", "disease"]
)

y_test = test["disease"]


print("Number of symptoms:", X_train.shape[1])
print("Number of diseases:", y_train.nunique())


# ============================================================
# 3. Create Random Forest model
# ============================================================

print("\nTraining Random Forest...")

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)


# ============================================================
# 4. Train model
# ============================================================

model.fit(X_train, y_train)

print("Training completed!")


# ============================================================
# 5. Make predictions
# ============================================================

y_pred = model.predict(X_test)


# ============================================================
# 6. Calculate evaluation metrics
# ============================================================

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)


# ============================================================
# 7. Display results
# ============================================================

print("\n==========================================")
print("HealSmart AI Model Evaluation")
print("==========================================")

print(f"Accuracy  : {accuracy:.4f}")
print(f"Precision : {precision:.4f}")
print(f"Recall    : {recall:.4f}")
print(f"F1 Score  : {f1:.4f}")


# Convert to percentage

print("\nPercentage Results:")
print(f"Accuracy  : {accuracy * 100:.2f}%")
print(f"Precision : {precision * 100:.2f}%")
print(f"Recall    : {recall * 100:.2f}%")
print(f"F1 Score  : {f1 * 100:.2f}%")


# ============================================================
# 8. Detailed classification report
# ============================================================

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)


# ============================================================
# 9. Confusion Matrix
# ============================================================

print("\nConfusion Matrix:")

labels = sorted(y_test.unique())

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

print(cm)


# ============================================================
# 10. Save new HealSmart model
# ============================================================

joblib.dump(
    model,
    "healsmart_model.pkl"
)


# Save the feature names

joblib.dump(
    list(X_train.columns),
    "healsmart_features.pkl"
)


print("\n==========================================")
print("Files saved successfully!")
print("healsmart_model.pkl")
print("healsmart_features.pkl")
print("==========================================")