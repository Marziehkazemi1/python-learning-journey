import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# --------------------------------------------------
# 1. Problem Definition
# --------------------------------------------------

# Goal:
# Predict whether a software module has a bug.
#
# Label:
# 0 = No Bug
# 1 = Bug


# --------------------------------------------------
# 2. Data Collection
# --------------------------------------------------

data = {
    "LOC": [
        120, 150, 200, 250, 300,
        350, 400, 450, 500, 550,
        600, 650, 700, 750, 800,
        850, 900, 950, 1000, 1100,
        130, 180, 230, 280, 330,
        380, 430, 480, 530, 580,
        630, 680, 730, 780, 830,
        880, 930, 980, 1050, 1150
    ],

    "Complexity": [
        3, 4, 5, 6, 7,
        8, 9, 10, 11, 12,
        13, 14, 15, 16, 17,
        18, 19, 20, 21, 22,
        4, 5, 6, 7, 8,
        9, 10, 11, 12, 13,
        14, 15, 16, 17, 18,
        19, 20, 21, 22, 23
    ],

    "Changes": [
        1, 2, 2, 3, 3,
        4, 5, 6, 7, 8,
        9, 10, 12, 13, 14,
        15, 17, 18, 20, 22,
        1, 2, 3, 3, 4,
        5, 6, 7, 8, 9,
        10, 11, 12, 14, 15,
        16, 18, 19, 21, 23
    ],

    "Bug": [
        0, 0, 0, 0, 0,
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        1, 1, 1, 1, 1,
        0, 0, 0, 0, 0,
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        1, 1, 1, 1, 1
    ]
}

df = pd.DataFrame(data)


# --------------------------------------------------
# 3. Data Exploration
# --------------------------------------------------

print("\nDataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nClass Distribution:")
print(df["Bug"].value_counts())


# --------------------------------------------------
# 4. Feature Engineering & Preprocessing
# --------------------------------------------------

# Select Features
X = df[["LOC", "Complexity", "Changes"]]

# Select Labels
y = df["Bug"]

print("\nX Shape:", X.shape)
print("y Shape:", y.shape)


# --------------------------------------------------
# 5. Train / Validation / Test Split
# --------------------------------------------------

# First split: 80% Train + Validation, 20% Test

X_train_val, X_test, y_train_val, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Second split: 75% Train, 25% Validation
# from the remaining 80% data

X_train, X_val, y_train, y_val = train_test_split(
    X_train_val,
    y_train_val,
    test_size=0.25,
    random_state=42,
    stratify=y_train_val
)

print("\nTrain Shape:", X_train.shape)
print("Validation Shape:", X_val.shape)
print("Test Shape:", X_test.shape)


# --------------------------------------------------
# 6. Model Selection
# --------------------------------------------------

model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)


# --------------------------------------------------
# 7. Model Training
# --------------------------------------------------

model.fit(X_train, y_train)


# --------------------------------------------------
# 8. Validation & Model Evaluation
# --------------------------------------------------

y_val_pred = model.predict(X_val)

val_accuracy = accuracy_score(y_val, y_val_pred)
val_precision = precision_score(y_val, y_val_pred, zero_division=0)
val_recall = recall_score(y_val, y_val_pred, zero_division=0)
val_f1 = f1_score(y_val, y_val_pred, zero_division=0)

print("\nValidation Results:")
print("Accuracy:", val_accuracy)
print("Precision:", val_precision)
print("Recall:", val_recall)
print("F1 Score:", val_f1)

print("\nValidation Confusion Matrix:")
print(confusion_matrix(y_val, y_val_pred))


# --------------------------------------------------
# 9. Final Training
# --------------------------------------------------

# Train the selected model on Train + Validation

model.fit(X_train_val, y_train_val)


# --------------------------------------------------
# 10. Final Testing
# --------------------------------------------------

y_test_pred = model.predict(X_test)

test_accuracy = accuracy_score(y_test, y_test_pred)
test_precision = precision_score(y_test, y_test_pred, zero_division=0)
test_recall = recall_score(y_test, y_test_pred, zero_division=0)
test_f1 = f1_score(y_test, y_test_pred, zero_division=0)

print("\nFinal Test Results:")
print("Accuracy:", test_accuracy)
print("Precision:", test_precision)
print("Recall:", test_recall)
print("F1 Score:", test_f1)

print("\nTest Confusion Matrix:")
print(confusion_matrix(y_test, y_test_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_test_pred, zero_division=0))


# --------------------------------------------------
# 11. Prediction on a New Software Module
# --------------------------------------------------

new_module = pd.DataFrame(
    [[720, 16, 13]],
    columns=["LOC", "Complexity", "Changes"]
)

prediction = model.predict(new_module)

print("\nNew Module Prediction:")

if prediction[0] == 1:
    print("The module is predicted to have a Bug.")
else:
    print("The module is predicted to have No Bug.")