# ============================================================
# Feature Scaling - Software Defect Prediction
# Complete Scikit-learn Example
# ============================================================

# 1. Import Libraries

import numpy as np
import pandas as pd

from sklearn.datasets import make_classification

from sklearn.model_selection import (
    train_test_split,
    cross_val_score,
    StratifiedKFold
)

from sklearn.preprocessing import (
    StandardScaler,
    MinMaxScaler,
    RobustScaler
)

from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# ============================================================
# 2. Create a Synthetic Software Defect Dataset
# ============================================================

X_array, y_array = make_classification(
    n_samples=500,
    n_features=5,
    n_informative=4,
    n_redundant=0,
    n_classes=2,
    weights=[0.7, 0.3],
    random_state=42
)

# Give each feature a different numerical scale

X_array[:, 0] = np.abs(X_array[:, 0]) * 1000
X_array[:, 1] = np.abs(X_array[:, 1]) * 10
X_array[:, 2] = np.abs(X_array[:, 2]) * 500
X_array[:, 3] = np.abs(X_array[:, 3]) * 5
X_array[:, 4] = np.abs(X_array[:, 4]) * 100

# Create DataFrame

df = pd.DataFrame(
    X_array,
    columns=[
        "LOC",
        "Complexity",
        "Code_Churn",
        "Developers",
        "Module_Age"
    ]
)

df["Defect"] = y_array

print("\nOriginal Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nFeature Statistics:")
print(df.describe())


# ============================================================
# 3. Separate Features and Target
# ============================================================

X = df.drop("Defect", axis=1)

y = df["Defect"]


# ============================================================
# 4. Split Dataset into Train and Test
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# ============================================================
# 5. Define Different Scaling Methods
# ============================================================

scalers = {
    "No Scaling": "passthrough",
    "StandardScaler": StandardScaler(),
    "MinMaxScaler": MinMaxScaler(),
    "RobustScaler": RobustScaler()
}


# ============================================================
# 6. Define Cross Validation
# ============================================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


# ============================================================
# 7. Compare Scaling Methods with Cross Validation
# ============================================================

results = []

for scaler_name, scaler in scalers.items():

    model = Pipeline(
        steps=[
            ("scaler", scaler),

            (
                "classifier",
                LogisticRegression(max_iter=2000)
            )
        ]
    )

    scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring="f1"
    )

    results.append({
        "Scaling Method": scaler_name,
        "Mean F1": scores.mean(),
        "Std F1": scores.std()
    })

    print(f"\n{scaler_name}")
    print("Fold Scores:", scores)
    print("Mean F1:", scores.mean())
    print("Std F1:", scores.std())


# ============================================================
# 8. Display Comparison Results
# ============================================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Mean F1",
    ascending=False
)

print("\nScaling Comparison:")
print(results_df.to_string(index=False))


# ============================================================
# 9. Select Best Scaling Method
# ============================================================

best_scaling_name = results_df.iloc[0]["Scaling Method"]

print("\nBest Scaling Method:", best_scaling_name)

best_scaler = scalers[best_scaling_name]


# ============================================================
# 10. Build Final Pipeline
# ============================================================

final_model = Pipeline(
    steps=[
        ("scaler", best_scaler),

        (
            "classifier",
            LogisticRegression(max_iter=2000)
        )
    ]
)


# ============================================================
# 11. Train Final Model
# ============================================================

final_model.fit(X_train, y_train)

print("\nFinal Model Training Completed!")


# ============================================================
# 12. Evaluate on Test Data
# ============================================================

y_pred = final_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(y_test, y_pred)

recall = recall_score(y_test, y_pred)

f1 = f1_score(y_test, y_pred)

print("\nFinal Test Results:")
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)


# ============================================================
# 13. Predict a New Software Module
# ============================================================

new_module = pd.DataFrame(
    {
        "LOC": [2500],
        "Complexity": [15],
        "Code_Churn": [1200],
        "Developers": [8],
        "Module_Age": [300]
    }
)

prediction = final_model.predict(new_module)

probability = final_model.predict_proba(new_module)

print("\nNew Module Prediction:")

print("Predicted Class:", prediction[0])

print(
    "Probability of Defect:",
    probability[0][1]
)

if prediction[0] == 1:
    print("The module is predicted to contain a defect.")
else:
    print("The module is predicted to be defect-free.")
