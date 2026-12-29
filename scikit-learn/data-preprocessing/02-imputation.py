import numpy as np
import pandas as pd

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score


# 1. Create a synthetic software defect dataset
X, y = make_classification(
    n_samples=500,
    n_features=6,
    n_informative=4,
    n_redundant=1,
    n_classes=2,
    random_state=42
)


# 2. Give names to features
feature_names = [
    "LOC",
    "Complexity",
    "Code_Churn",
    "Developers",
    "Code_Age",
    "Coupling"
]

X = pd.DataFrame(X, columns=feature_names)


# 3. Introduce missing values
rng = np.random.default_rng(42)

missing_mask = rng.random(X.shape) < 0.05

X = X.mask(missing_mask)


# 4. Inspect missing values
print("Missing values:")
print(X.isna().sum())

print("\nMissing percentage:")
print(X.isna().mean() * 100)


# 5. Split data into train and test
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 6. Build the preprocessing and model pipeline
model = make_pipeline(
    SimpleImputer(
        strategy="median",
        add_indicator=True
    ),
    StandardScaler(),
    LogisticRegression(
        max_iter=1000,
        random_state=42
    )
)


# 7. Train the model
model.fit(X_train, y_train)


# 8. Make predictions
y_pred = model.predict(X_test)


# 9. Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\nAccuracy:", accuracy)
print("F1 Score:", f1)


# 10. Predict a new software module
new_module = pd.DataFrame(
    [[350, np.nan, 20, 3, 12, 5]],
    columns=feature_names
)

prediction = model.predict(new_module)

print("\nNew module prediction:", prediction[0])
