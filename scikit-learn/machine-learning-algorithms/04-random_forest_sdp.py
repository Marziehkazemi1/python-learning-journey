from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (
    train_test_split,
    cross_val_score
)
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
    matthews_corrcoef
)

# 1. Create a sample software defect dataset
X, y = make_classification(
    n_samples=2000,
    n_features=3,
    n_informative=3,
    n_redundant=0,
    weights=[0.75, 0.25],
    random_state=42
)

# 2. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# 3. Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=5,
    min_samples_split=5,
    min_samples_leaf=2,
    max_features="sqrt",
    class_weight="balanced",
    random_state=42
)

# 4. Train the model
model.fit(X_train, y_train)

# 5. Predict test data
y_pred = model.predict(X_test)

# 6. Predict probabilities
y_proba = model.predict_proba(X_test)[:, 1]

# 7. Evaluate the model
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("AUC:", roc_auc_score(y_test, y_proba))
print("MCC:", matthews_corrcoef(y_test, y_pred))

# 8. Cross Validation
scores = cross_val_score(
    model,
    X_train,
    y_train,
    cv=5,
    scoring="roc_auc"
)

print("\nCross Validation AUC Scores:", scores)
print("Mean CV AUC:", scores.mean())

# 9. Feature Importance
print("\nFeature Importances:")
print(model.feature_importances_)
