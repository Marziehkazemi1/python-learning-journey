import pandas as pd

from sklearn.datasets import make_classification

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_validate
)

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# ==========================================
# 1. Create a synthetic software dataset
# ==========================================

X, y = make_classification(
    n_samples=1200,
    n_features=8,
    n_informative=5,
    n_redundant=2,
    n_repeated=0,
    n_classes=2,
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

X = pd.DataFrame(X, columns=feature_names)

print("Dataset shape:", X.shape)

print("\nClass distribution:")
print(pd.Series(y).value_counts())


# ==========================================
# 2. Split the dataset
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# ==========================================
# 3. Build Logistic Regression Pipeline
# ==========================================

pipeline = Pipeline([
    ("scaler", StandardScaler()),

    ("model", LogisticRegression(
        C=1.0,
        penalty="l2",
        solver="lbfgs",
        max_iter=2000,
        class_weight="balanced",
        random_state=42
    ))
])


# ==========================================
# 4. Cross Validation
# ==========================================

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

cv_results = cross_validate(
    pipeline,
    X_train,
    y_train,
    cv=cv,
    scoring=scoring
)

print("\nCross Validation Results")

for metric in scoring:
    scores = cv_results[f"test_{metric}"]

    print(
        f"{metric}: "
        f"{scores.mean():.4f} "
        f"+/- {scores.std():.4f}"
    )


# ==========================================
# 5. Train the final model
# ==========================================

pipeline.fit(X_train, y_train)

print("\nFinal model trained successfully.")


# ==========================================
# 6. Predict on Test data
# ==========================================

y_pred = pipeline.predict(X_test)

y_probability = pipeline.predict_proba(X_test)[:, 1]


# ==========================================
# 7. Evaluate the model
# ==========================================

print("\nTest Results")

print(
    "Accuracy:",
    round(accuracy_score(y_test, y_pred), 4)
)

print(
    "Precision:",
    round(precision_score(y_test, y_pred, zero_division=0), 4)
)

print(
    "Recall:",
    round(recall_score(y_test, y_pred, zero_division=0), 4)
)

print(
    "F1 Score:",
    round(f1_score(y_test, y_pred, zero_division=0), 4)
)

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Clean", "Buggy"],
        zero_division=0
    )
)


# ==========================================
# 8. Change the classification threshold
# ==========================================

threshold = 0.30

y_pred_custom = (
    y_probability >= threshold
).astype(int)

print("\nResults with Custom Threshold:", threshold)

print(
    "Precision:",
    round(
        precision_score(
            y_test,
            y_pred_custom,
            zero_division=0
        ),
        4
    )
)

print(
    "Recall:",
    round(
        recall_score(
            y_test,
            y_pred_custom,
            zero_division=0
        ),
        4
    )
)

print(
    "F1 Score:",
    round(
        f1_score(
            y_test,
            y_pred_custom,
            zero_division=0
        ),
        4
    )
)


# ==========================================
# 9. Inspect model coefficients
# ==========================================

model = pipeline.named_steps["model"]

coefficients = pd.DataFrame({
    "Feature": feature_names,
    "Coefficient": model.coef_[0]
})

coefficients["Absolute_Importance"] = (
    coefficients["Coefficient"].abs()
)

coefficients = coefficients.sort_values(
    by="Absolute_Importance",
    ascending=False
)

print("\nModel Coefficients:")

print(
    coefficients[
        ["Feature", "Coefficient"]
    ].to_string(index=False)
)


# ==========================================
# 10. Predict a new software module
# ==========================================

new_module = pd.DataFrame(
    [[1.2, 1.8, 2.0, -0.5, 1.5, 0.9, -0.2, 0.7]],
    columns=feature_names
)

prediction = pipeline.predict(new_module)

probability = pipeline.predict_proba(new_module)

print("\nNew Module Prediction")

print(
    "Predicted class:",
    "Buggy" if prediction[0] == 1 else "Clean"
)

print(
    "Probability of Bug:",
    round(probability[0][1], 4)
)