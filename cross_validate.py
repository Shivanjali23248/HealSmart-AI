import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate


# ============================================================
# Load HealSmart dataset
# ============================================================

print("Loading HealSmart dataset...")

df = pd.read_csv("HealSmart_Synthetic_Dataset.csv")

# Remove unwanted columns
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Separate features and target
X = df.drop(columns=["case_id", "disease"])
y = df["disease"]


print("\nDataset information:")
print("Total cases :", len(df))
print("Symptoms    :", X.shape[1])
print("Diseases    :", y.nunique())


# ============================================================
# Create Random Forest
# ============================================================

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)


# ============================================================
# 5-Fold Stratified Cross Validation
# ============================================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


scoring = [
    "accuracy",
    "precision_weighted",
    "recall_weighted",
    "f1_weighted"
]


print("\nRunning 5-Fold Cross-Validation...")


results = cross_validate(
    model,
    X,
    y,
    cv=cv,
    scoring=scoring
)


# ============================================================
# Display individual fold results
# ============================================================

print("\n==============================================")
print("        5-FOLD CROSS-VALIDATION RESULTS")
print("==============================================")


for i in range(5):

    print(f"\nFold {i + 1}")

    print(
        f"Accuracy  : "
        f"{results['test_accuracy'][i]:.4f}"
    )

    print(
        f"Precision : "
        f"{results['test_precision_weighted'][i]:.4f}"
    )

    print(
        f"Recall    : "
        f"{results['test_recall_weighted'][i]:.4f}"
    )

    print(
        f"F1 Score  : "
        f"{results['test_f1_weighted'][i]:.4f}"
    )


# ============================================================
# Calculate mean and standard deviation
# ============================================================

accuracy_mean = results["test_accuracy"].mean()
accuracy_std = results["test_accuracy"].std()

precision_mean = results["test_precision_weighted"].mean()
precision_std = results["test_precision_weighted"].std()

recall_mean = results["test_recall_weighted"].mean()
recall_std = results["test_recall_weighted"].std()

f1_mean = results["test_f1_weighted"].mean()
f1_std = results["test_f1_weighted"].std()


# ============================================================
# Final results
# ============================================================

print("\n==============================================")
print("           FINAL CROSS-VALIDATION")
print("==============================================")


print(
    f"\nAccuracy  : "
    f"{accuracy_mean * 100:.2f}% "
    f"+/- {accuracy_std * 100:.2f}%"
)

print(
    f"Precision : "
    f"{precision_mean * 100:.2f}% "
    f"+/- {precision_std * 100:.2f}%"
)

print(
    f"Recall    : "
    f"{recall_mean * 100:.2f}% "
    f"+/- {recall_std * 100:.2f}%"
)

print(
    f"F1 Score  : "
    f"{f1_mean * 100:.2f}% "
    f"+/- {f1_std * 100:.2f}%"
)


# ============================================================
# Training time
# ============================================================

print(
    f"\nAverage training time: "
    f"{results['fit_time'].mean():.4f} seconds"
)


print("\nCross-validation completed successfully.")