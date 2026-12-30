import pandas as pd

from sklearn.datasets import make_classification
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score
)
from sklearn.preprocessing import StandardScaler

from sklearn.feature_selection import (
    SelectKBest,
    f_classif,
    SelectFromModel
)

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# ==================================
# 1. Create a synthetic dataset
# ==================================

X, y = make_classification(
    n_samples=500,
    n_features=20,
    n_informative=8,
    n_redundant=5,
    n_repeated=0,
    n_classes=2,
    weights=[0.7, 0.3],
    random_state=42
)

feature_names = [
    f"Feature_{i}"
    for i in range(1, 21)
]

X = pd.DataFrame(
    X,
    columns=feature_names
)

y = pd.Series(
    y,
    name="Defect"
)

print("Dataset shape:", X.shape)

print("\nTarget distribution:")
print(y.value_counts())


# ==================================
# 2. Split the dataset
# ==================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# ==================================
# 3. Define Feature Selection methods
# ==================================

models = {

    "Without Feature Selection": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000))
    ]),

    "SelectKBest": Pipeline([
        ("scaler", StandardScaler()),
        ("selector", SelectKBest(
            score_func=f_classif,
            k=8
        )),
        ("model", LogisticRegression(max_iter=1000))
    ]),

    "L1 Feature Selection": Pipeline([
        ("scaler", StandardScaler()),
        ("selector", SelectFromModel(
            LogisticRegression(
                penalty="l1",
                solver="liblinear",
                C=0.1,
                max_iter=1000
            )
        )),
        ("model", LogisticRegression(max_iter=1000))
    ])
}


# ==================================
# 4. Cross Validation
# ==================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

results = []

for name, pipeline in models.items():

    scores = cross_val_score(
        pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring="f1"
    )

    results.append({
        "Method": name,
        "Mean F1": scores.mean(),
        "Std F1": scores.std()
    })


results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Mean F1",
    ascending=False
)

print("\nCross Validation Results:")
print(results_df.to_string(index=False))


# ==================================
# 5. Select the best method
# ==================================

best_method = results_df.iloc[0]["Method"]

best_model = models[best_method]

print("\nBest method:", best_method)


# ==================================
# 6. Train on all training data
# ==================================

best_model.fit(
    X_train,
    y_train
)


# ==================================
# 7. Evaluate on test data
# ==================================

y_pred = best_model.predict(X_test)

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
    "F1 Score:",
    f1_score(y_test, y_pred, zero_division=0)
)


# ==================================
# 8. Show selected features
# ==================================

if "selector" in best_model.named_steps:

    selector = best_model.named_steps["selector"]

    selected_mask = selector.get_support()

    selected_features = X.columns[selected_mask]

    print("\nSelected Features:")
    print(selected_features.tolist())

else:

    print("\nThe selected model uses all features.")


# ==================================
# 9. Predict a new software module
# ==================================

new_module = pd.DataFrame(
    [[0.5] * 20],
    columns=feature_names
)

prediction = best_model.predict(new_module)

probability = best_model.predict_proba(new_module)

print("\nNew Module Prediction:", prediction[0])

print(
    "Probability of Defect:",
    probability[0][1]
)
