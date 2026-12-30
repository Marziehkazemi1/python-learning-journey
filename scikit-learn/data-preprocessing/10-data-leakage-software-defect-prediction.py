import pandas as pd

from sklearn.datasets import make_classification
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score
)

from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# =========================================
# 1. Create a synthetic defect prediction dataset
# =========================================

X, y = make_classification(
    n_samples=1000,
    n_features=20,
    n_informative=8,
    n_redundant=5,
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


# =========================================
# 2. Add missing values
# =========================================

X.loc[10:20, "Feature_1"] = float("nan")
X.loc[30:40, "Feature_5"] = float("nan")

print("Dataset shape:", X.shape)

print("\nMissing values:")
print(X.isnull().sum())


# =========================================
# 3. Split into Train and Test
# =========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# =========================================
# 4. WRONG APPROACH: Preprocessing before CV
# =========================================

print("\n--- WRONG APPROACH ---")

# Impute the entire training dataset before CV
imputer = SimpleImputer(strategy="median")

X_train_imputed = imputer.fit_transform(X_train)

# Scale the entire training dataset before CV
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train_imputed)

# Select features using the entire training dataset
selector = SelectKBest(
    score_func=f_classif,
    k=10
)

X_train_selected = selector.fit_transform(
    X_train_scaled,
    y_train
)

model = LogisticRegression(max_iter=1000)

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

wrong_scores = cross_val_score(
    model,
    X_train_selected,
    y_train,
    cv=cv,
    scoring="f1"
)

print("Wrong CV F1 scores:", wrong_scores)

print("Wrong Mean CV F1:", wrong_scores.mean())


# =========================================
# 5. CORRECT APPROACH: Pipeline
# =========================================

print("\n--- CORRECT APPROACH ---")

correct_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),

    ("scaler", StandardScaler()),

    ("selector", SelectKBest(
        score_func=f_classif,
        k=10
    )),

    ("model", LogisticRegression(max_iter=1000))
])

correct_scores = cross_val_score(
    correct_pipeline,
    X_train,
    y_train,
    cv=cv,
    scoring="f1"
)

print("Correct CV F1 scores:", correct_scores)

print("Correct Mean CV F1:", correct_scores.mean())


# =========================================
# 6. Train final model on all training data
# =========================================

correct_pipeline.fit(
    X_train,
    y_train
)


# =========================================
# 7. Evaluate on untouched Test data
# =========================================

y_pred = correct_pipeline.predict(X_test)

print("\n--- FINAL TEST RESULTS ---")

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


# =========================================
# 8. Show selected features
# =========================================

selector = correct_pipeline.named_steps["selector"]

selected_mask = selector.get_support()

selected_features = X.columns[selected_mask]

print("\nSelected Features:")
print(selected_features.tolist())


# =========================================
# 9. Predict a new software module
# =========================================

new_module = pd.DataFrame(
    [[0.5] * 20],
    columns=feature_names
)

prediction = correct_pipeline.predict(new_module)

probability = correct_pipeline.predict_proba(new_module)

print("\nNew Module Prediction:", prediction[0])

print(
    "Probability of Defect:",
    probability[0][1]
)
