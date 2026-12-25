import pandas as pd

# ============================================================
# HealSmart AI - Dataset Comparison
# ============================================================

OLD_TRAIN = "dataset/Training.csv"
OLD_TEST = "dataset/Testing.csv"

NEW_TRAIN = "dataset/HealSmart_Training.csv"
NEW_TEST = "dataset/HealSmart_Testing.csv"


def inspect_dataset(name, train_file, test_file):

    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)

    train = pd.read_csv(train_file)
    test = pd.read_csv(test_file)

    # Remove unwanted columns
    train = train.loc[:, ~train.columns.str.contains("^Unnamed")]
    test = test.loc[:, ~test.columns.str.contains("^Unnamed")]

    print("\nTraining records :", len(train))
    print("Testing records  :", len(test))
    print("Total records    :", len(train) + len(test))

    print("\nTotal columns    :", len(train.columns))

    # Find disease/target column
    if "prognosis" in train.columns:
        target = "prognosis"
    elif "disease" in train.columns:
        target = "disease"
    else:
        target = None

    if target:
        print("Target column    :", target)
        print("Number of diseases:", train[target].nunique())

        print("\nDiseases:")
        for disease in sorted(train[target].unique()):
            print(" -", disease)

    # Identify feature columns
    exclude = ["case_id", "disease", "prognosis"]

    features = [
        column
        for column in train.columns
        if column not in exclude
    ]

    print("\nNumber of features:", len(features))

    print("\nFeature columns:")
    for i, feature in enumerate(features, 1):
        print(f"{i:2}. {feature}")

    return train, test


# ============================================================
# Inspect original dataset
# ============================================================

try:

    old_train, old_test = inspect_dataset(
        "ORIGINAL READY-MADE DATASET",
        OLD_TRAIN,
        OLD_TEST
    )

except FileNotFoundError as e:

    print("\nOriginal dataset not found:")
    print(e)


# ============================================================
# Inspect HealSmart dataset
# ============================================================

try:

    new_train, new_test = inspect_dataset(
        "NEW HEALSMART DATASET",
        NEW_TRAIN,
        NEW_TEST
    )

except FileNotFoundError as e:

    print("\nHealSmart dataset not found:")
    print(e)


print("\n" + "=" * 70)
print("Dataset comparison completed.")
print("=" * 70)