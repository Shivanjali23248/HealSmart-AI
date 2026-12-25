import pandas as pd

# ============================================================
# HealSmart AI - Dataset Quality Check
# ============================================================

TRAIN_FILE = "dataset/HealSmart_Training.csv"
TEST_FILE = "dataset/HealSmart_Testing.csv"


print("=" * 60)
print("        HealSmart AI Dataset Quality Check")
print("=" * 60)


# ------------------------------------------------------------
# 1. Load datasets
# ------------------------------------------------------------

try:
    train = pd.read_csv(TRAIN_FILE)
    test = pd.read_csv(TEST_FILE)

    print("\nDatasets loaded successfully.")

except FileNotFoundError as e:
    print("\nERROR: Dataset file not found.")
    print(e)
    exit()


# Remove accidental unnamed columns

train = train.loc[:, ~train.columns.str.contains("^Unnamed")]
test = test.loc[:, ~test.columns.str.contains("^Unnamed")]


# ------------------------------------------------------------
# 2. Basic information
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("1. BASIC DATASET INFORMATION")
print("=" * 60)

print(f"Training records : {len(train)}")
print(f"Testing records  : {len(test)}")

print(f"Training columns  : {len(train.columns)}")
print(f"Testing columns   : {len(test.columns)}")


# ------------------------------------------------------------
# 3. Identify columns
# ------------------------------------------------------------

feature_columns = [
    column
    for column in train.columns
    if column not in ["case_id", "disease"]
]

print(f"\nNumber of symptom features: {len(feature_columns)}")

print("\nSymptom features:")

for i, symptom in enumerate(feature_columns, start=1):
    print(f"{i:2}. {symptom}")


# ------------------------------------------------------------
# 4. Disease information
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("2. DISEASE INFORMATION")
print("=" * 60)

train_diseases = sorted(train["disease"].unique())
test_diseases = sorted(test["disease"].unique())

print(f"Training diseases: {len(train_diseases)}")
print(f"Testing diseases : {len(test_diseases)}")

print("\nDiseases:")

for disease in train_diseases:
    print("-", disease)


# ------------------------------------------------------------
# 5. Missing values
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("3. MISSING VALUES")
print("=" * 60)

train_missing = train.isnull().sum()
test_missing = test.isnull().sum()

total_train_missing = train_missing.sum()
total_test_missing = test_missing.sum()

print(f"Training missing values: {total_train_missing}")
print(f"Testing missing values : {total_test_missing}")


if total_train_missing == 0 and total_test_missing == 0:
    print("PASS: No missing values found.")
else:
    print("WARNING: Missing values detected.")

    print("\nTraining:")
    print(train_missing[train_missing > 0])

    print("\nTesting:")
    print(test_missing[test_missing > 0])


# ------------------------------------------------------------
# 6. Check binary values
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("4. BINARY VALUE CHECK")
print("=" * 60)

valid_values = {0, 1}

invalid_columns = []

for column in feature_columns:

    train_values = set(train[column].dropna().unique())
    test_values = set(test[column].dropna().unique())

    all_values = train_values.union(test_values)

    invalid_values = all_values - valid_values

    if invalid_values:
        invalid_columns.append(
            (column, invalid_values)
        )


if not invalid_columns:
    print("PASS: All symptom values are 0 or 1.")
else:
    print("WARNING: Invalid values found.")

    for column, values in invalid_columns:
        print(
            f"{column}: invalid values = {values}"
        )


# ------------------------------------------------------------
# 7. Duplicate rows
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("5. DUPLICATE CHECK")
print("=" * 60)

train_duplicates = train.duplicated().sum()
test_duplicates = test.duplicated().sum()

print(f"Duplicate rows in training: {train_duplicates}")
print(f"Duplicate rows in testing : {test_duplicates}")


if train_duplicates == 0 and test_duplicates == 0:
    print("PASS: No duplicate rows found.")
else:
    print("WARNING: Duplicate rows found.")


# ------------------------------------------------------------
# 8. Duplicate case IDs
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("6. CASE ID CHECK")
print("=" * 60)

train_id_duplicates = train["case_id"].duplicated().sum()
test_id_duplicates = test["case_id"].duplicated().sum()

print(
    f"Duplicate training case IDs: "
    f"{train_id_duplicates}"
)

print(
    f"Duplicate testing case IDs : "
    f"{test_id_duplicates}"
)


if train_id_duplicates == 0 and test_id_duplicates == 0:
    print("PASS: Case IDs are unique.")
else:
    print("WARNING: Duplicate case IDs found.")


# ------------------------------------------------------------
# 9. Class distribution
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("7. TRAINING CLASS DISTRIBUTION")
print("=" * 60)

train_distribution = train["disease"].value_counts()

print(train_distribution)


print("\n" + "=" * 60)
print("8. TESTING CLASS DISTRIBUTION")
print("=" * 60)

test_distribution = test["disease"].value_counts()

print(test_distribution)


# ------------------------------------------------------------
# 10. Check class balance
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("9. CLASS BALANCE")
print("=" * 60)

print(
    f"Smallest training class: "
    f"{train_distribution.min()}"
)

print(
    f"Largest training class : "
    f"{train_distribution.max()}"
)

if train_distribution.min() == train_distribution.max():
    print("PASS: Training classes are perfectly balanced.")
else:
    print(
        "INFO: Training classes have different sizes."
    )


# ------------------------------------------------------------
# 11. Check diseases in both datasets
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("10. TRAIN/TEST DISEASE CONSISTENCY")
print("=" * 60)

missing_from_test = set(train_diseases) - set(test_diseases)
extra_in_test = set(test_diseases) - set(train_diseases)


if not missing_from_test and not extra_in_test:
    print(
        "PASS: All diseases exist in both "
        "training and testing datasets."
    )
else:

    if missing_from_test:
        print(
            "Diseases missing from testing:"
        )
        print(missing_from_test)

    if extra_in_test:
        print(
            "Extra diseases in testing:"
        )
        print(extra_in_test)


# ------------------------------------------------------------
# 12. Check train/test overlap
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("11. TRAIN/TEST CASE OVERLAP")
print("=" * 60)

train_ids = set(train["case_id"])
test_ids = set(test["case_id"])

overlap = train_ids.intersection(test_ids)

print(f"Overlapping case IDs: {len(overlap)}")


if len(overlap) == 0:
    print(
        "PASS: No case IDs are shared between "
        "training and testing."
    )
else:
    print(
        "WARNING: Training and testing contain "
        "the same case IDs."
    )


# ------------------------------------------------------------
# 13. Dataset shape
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("12. FINAL DATASET SUMMARY")
print("=" * 60)

print(f"Total records : {len(train) + len(test)}")
print(f"Symptoms      : {len(feature_columns)}")
print(f"Diseases      : {len(train_diseases)}")

print("\nTraining/Test split:")

print(
    f"Training: "
    f"{len(train) / (len(train) + len(test)) * 100:.2f}%"
)

print(
    f"Testing : "
    f"{len(test) / (len(train) + len(test)) * 100:.2f}%"
)


print("\n" + "=" * 60)
print("Dataset quality check completed.")
print("=" * 60)