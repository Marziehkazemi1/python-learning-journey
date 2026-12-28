from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 1. Load Dataset
X, y = load_breast_cancer(return_X_y=True)

print("Original X shape:", X.shape)
print("Original y shape:", y.shape)


# 2. Split: Train + Validation / Test
X_train_val, X_test, y_train_val, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nAfter first split:")
print("X_train_val:", X_train_val.shape)
print("X_test:", X_test.shape)
print("y_train_val:", y_train_val.shape)
print("y_test:", y_test.shape)


# 3. Split: Train / Validation
X_train, X_val, y_train, y_val = train_test_split(
    X_train_val,
    y_train_val,
    test_size=0.25,
    random_state=42,
    stratify=y_train_val
)

print("\nAfter second split:")
print("X_train:", X_train.shape)
print("X_val:", X_val.shape)
print("y_train:", y_train.shape)
print("y_val:", y_val.shape)


# 4. Create Model
model = DecisionTreeClassifier(
    max_depth=4,
    random_state=42
)


# 5. Train Model
model.fit(X_train, y_train)


# 6. Predict on Validation Data
y_val_pred = model.predict(X_val)


# 7. Evaluate Validation Accuracy
val_accuracy = accuracy_score(y_val, y_val_pred)

print("\nValidation Accuracy:", val_accuracy)


# 8. Train Final Model on Train + Validation
model.fit(X_train_val, y_train_val)


# 9. Predict on Test Data
y_test_pred = model.predict(X_test)


# 10. Evaluate Final Test Accuracy
test_accuracy = accuracy_score(y_test, y_test_pred)

print("Test Accuracy:", test_accuracy)