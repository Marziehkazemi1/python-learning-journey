
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# 1. Create a software defect dataset
data = {
    "LOC": [
        100, 150, 200, 250, 300,
        350, 400, 450, 500, 550,
        600, 650, 700, 750, 800,
        850, 900, 950, 1000, 1100
    ],
    "Complexity": [
        2, 3, 4, np.nan, 5,
        6, 7, 8, 9, np.nan,
        10, 11, 12, 13, 14,
        15, 16, 17, 18, 19
    ],
    "Code_Churn": [
        5, 8, 10, 12, 15,
        18, np.nan, 22, 25, 28,
        30, 32, 35, 38, 40,
        42, 45, 48, 50, 55
    ],
    "Defect": [
        0, 0, 0, 0, 0,
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        1, 1, 1, 1, 1
    ]
}

df = pd.DataFrame(data)


# 2. Display the dataset
print("Original Dataset:")
print(df)


# 3. Count missing values in each column
print("\nMissing values per column:")
print(df.isna().sum())


# 4. Calculate missing percentage
missing_percentage = df.isna().mean() * 100

print("\nMissing percentage:")
print(missing_percentage)


# 5. Separate features and target
X = df.drop(columns=["Defect"])
y = df["Defect"]


# 6. Split data into train and test
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)


# 7. Create a preprocessing + model pipeline
model = make_pipeline(
    SimpleImputer(strategy="median"),    #Replacing missing values ​​with the mean
    LogisticRegression(max_iter=1000)
)


# 8. Train the model
model.fit(X_train, y_train)


# 9. Predict test data
y_pred = model.predict(X_test)


# 10. Evaluate the model
accuracy = accuracy_score(y_test, y_pred)

print("\nTest predictions:")
print(y_pred)

print("\nActual labels:")
print(y_test.to_numpy())

print("\nAccuracy:")
print(accuracy)
