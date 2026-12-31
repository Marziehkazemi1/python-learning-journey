import pandas as pd

from sklearn.datasets import make_classification
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# 1. Generate a synthetic software defect dataset

X, y = make_classification(
    n_samples=1200,
    n_features=8,
    n_informative=5,
    n_redundant=2,
    weights=[0.8, 0.2],
    class_sep=0.8,
    random_state=42
)

feature_names = [
    "LOC",
    "Complexity",
    "Changes",
    "Developers",
    "Code_Churn",
    "Coupling",
    "Cohesion",
    "Age"
]

df = pd.DataFrame(X, columns=feature_names)
df["Bug"] = y

print("Dataset shape:", df.shape)
print("\nClass distribution:")
print(df["Bug"].value_counts())


# 2. Split dataset into train and test

X = df.drop(columns=["Bug"])
y = df["Bug"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)


# 3. Define candidate K values

k_values = [3, 5, 7, 9, 11, 15, 21]

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = {
    "accuracy": "accuracy",
    "precision": "precision",
    "recall": "recall",
    "f1": "f1"
}

results = []


# 4. Compare different K values using Cross Validation

for k in k_values:

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        (
            "model",
            KNeighborsClassifier(
                n_neighbors=k,
                weights="distance",
                metric="minkowski",
                p=2
            )
        )
    ])

    scores = cross_validate(
        pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring,
        n_jobs=-1
    )

    results.append({
        "K": k,
        "Accuracy": scores["test_accuracy"].mean(),
        "Precision": scores["test_precision"].mean(),
        "Recall": scores["test_recall"].mean(),
        "F1": scores["test_f1"].mean()
    })


results_df = pd.DataFrame(results)

print("\nCross Validation Results:")
print(results_df.round(4))


# 5. Select the best K based on F1

best_index = results_df["F1"].idxmax()

best_k = int(results_df.loc[best_index, "K"])

print("\nBest K:", best_k)


# 6. Build and train the final model

final_model = Pipeline([
    ("scaler", StandardScaler()),
    (
        "model",
        KNeighborsClassifier(
            n_neighbors=best_k,
            weights="distance",
            metric="minkowski",
            p=2
        )
    )
])

final_model.fit(X_train, y_train)


# 7. Make predictions on test data

y_pred = final_model.predict(X_test)

y_proba = final_model.predict_proba(X_test)[:, 1]


# 8. Evaluate the final model

print("\nFinal Test Results")

print(
    "Accuracy:",
    accuracy_score(y_test, y_pred)
)

print(
    "Precision:",
    precision_score(y_test, y_pred, zero_division=0)
)

print(
    "Recall:",
    recall_score(y_test, y_pred, zero_division=0)
)

print(
    "F1:",
    f1_score(y_test, y_pred, zero_division=0)
)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# 9. Predict a new software module

new_module = pd.DataFrame(
    [[
        250,
        12,
        18,
        4,
        90,
        0.65,
        0.40,
        15
    ]],
    columns=feature_names
)

prediction = final_model.predict(new_module)[0]

bug_probability = final_model.predict_proba(
    new_module
)[0][1]

print("\nNew Module Prediction")

print("Predicted class:", prediction)

print(
    "Bug probability:",
    round(bug_probability, 4)
)

if prediction == 1:
    print("The module is predicted as BUGGY.")
else:
    print("The module is predicted as CLEAN.")