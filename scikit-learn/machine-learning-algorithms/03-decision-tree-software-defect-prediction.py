import pandas as pd

from sklearn.datasets import make_classification
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    GridSearchCV
)
from sklearn.tree import DecisionTreeClassifier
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


# 3. Define Decision Tree model

model = DecisionTreeClassifier(
    random_state=42
)


# 4. Define hyperparameter search space

param_grid = {
    "criterion": ["gini", "entropy"],
    "max_depth": [3, 5, 7, 10, None],
    "min_samples_split": [2, 10, 20],
    "min_samples_leaf": [1, 5, 10],
    "class_weight": [None, "balanced"]
}


# 5. Cross Validation

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

grid_search = GridSearchCV(
    estimator=model,
    param_grid=param_grid,
    scoring="f1",
    cv=cv,
    n_jobs=-1,
    refit=True
)

grid_search.fit(X_train, y_train)


# 6. Display best parameters

print("\nBest Parameters:")
print(grid_search.best_params_)

print("\nBest Cross Validation F1:")
print(grid_search.best_score_)


# 7. Get the best model

best_model = grid_search.best_estimator_


# 8. Predict on test data

y_pred = best_model.predict(X_test)


# 9. Evaluate the model

print("\nTest Results")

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


# 10. Feature Importance

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": best_model.feature_importances_
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance:")
print(importance_df)


# 11. Predict a new software module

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

prediction = best_model.predict(new_module)[0]

bug_probability = best_model.predict_proba(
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