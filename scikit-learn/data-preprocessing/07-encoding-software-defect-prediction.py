# ============================================================
# Encoding - Software Defect Prediction
# Complete Scikit-learn Example
# ============================================================

# 1. Import Libraries

import pandas as pd

from sklearn.model_selection import train_test_split, cross_val_score

from sklearn.preprocessing import (
    StandardScaler,
    OrdinalEncoder,
    OneHotEncoder
)

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score, f1_score


# ============================================================
# 2. Create Dataset
# ============================================================

data = {
    "LOC": [
        1200, 800, 2000, 500, 1500,
        700, 1800, 900, 2200, 600,
        1300, 750, 1700, 450, 1600,
        950, 2100, 550, 1400, 850,
        1900, 650, 1100, 400, 1750
    ],

    "Code_Churn": [
        300, 100, 500, 50, 400,
        80, 450, 120, 600, 60,
        320, 90, 380, 40, 350,
        130, 550, 70, 310, 110,
        480, 65, 250, 30, 420
    ],

    "Complexity": [
        "High", "Low", "High", "Low", "Medium",
        "Low", "High", "Medium", "High", "Low",
        "Medium", "Low", "High", "Low", "High",
        "Medium", "High", "Low", "Medium", "Low",
        "High", "Low", "Medium", "Low", "High"
    ],

    "Language": [
        "Python", "Java", "JavaScript", "Python", "Java",
        "Python", "JavaScript", "Java", "Python", "Java",
        "JavaScript", "Python", "Java", "Python", "JavaScript",
        "Java", "Python", "JavaScript", "Java", "Python",
        "Java", "JavaScript", "Python", "Java", "JavaScript"
    ],

    "Project_Type": [
        "Web", "Mobile", "Web", "Desktop", "Mobile",
        "Web", "Desktop", "Mobile", "Web", "Desktop",
        "Web", "Mobile", "Desktop", "Web", "Mobile",
        "Desktop", "Web", "Mobile", "Desktop", "Web",
        "Mobile", "Desktop", "Web", "Mobile", "Desktop"
    ],

    "Defect": [
        1, 0, 1, 0, 1,
        0, 1, 0, 1, 0,
        1, 0, 1, 0, 1,
        0, 1, 0, 1, 0,
        1, 0, 1, 0, 1
    ]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)


# ============================================================
# 3. Separate Features (X) and Target (y)
# ============================================================

X = df.drop("Defect", axis=1)

y = df["Defect"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())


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
# 5. Define Feature Types
# ============================================================

# Numerical features
numeric_features = [
    "LOC",
    "Code_Churn"
]

# Ordinal categorical features
ordinal_features = [
    "Complexity"
]

# Nominal categorical features
categorical_features = [
    "Language",
    "Project_Type"
]


# ============================================================
# 6. Create ColumnTransformer
# ============================================================

preprocessor = ColumnTransformer(
    transformers=[

        # Scale numerical features
        (
            "num",
            StandardScaler(),
            numeric_features
        ),

        # Encode ordinal features
        (
            "ord",
            OrdinalEncoder(
                categories=[
                    ["Low", "Medium", "High"]
                ],
                handle_unknown="use_encoded_value",
                unknown_value=-1
            ),
            ordinal_features
        ),

        # Encode nominal features
        (
            "cat",
            OneHotEncoder(
                handle_unknown="ignore",
                sparse_output=False
            ),
            categorical_features
        )

    ]
)


# ============================================================
# 7. Create Complete Pipeline
# ============================================================

model = Pipeline(
    steps=[

        # Preprocessing
        (
            "preprocessing",
            preprocessor
        ),

        # Machine Learning Model
        (
            "classifier",
            LogisticRegression(max_iter=1000)
        )

    ]
)


# ============================================================
# 8. Cross Validation
# ============================================================

scores = cross_val_score(
    model,
    X_train,
    y_train,
    cv=5,
    scoring="f1"
)

print("\nCross Validation Results:")
print("F1 Scores:", scores)

print("Mean F1 Score:", scores.mean())


# ============================================================
# 9. Train Final Model
# ============================================================

model.fit(X_train, y_train)

print("\nModel Training Completed!")


# ============================================================
# 10. Show Encoded Feature Names
# ============================================================

feature_names = (
    model
    .named_steps["preprocessing"]
    .get_feature_names_out()
)

print("\nEncoded Feature Names:")
print(feature_names)


# ============================================================
# 11. Make Predictions
# ============================================================

y_pred = model.predict(X_test)

print("\nActual Values:")
print(y_test.to_numpy())

print("\nPredicted Values:")
print(y_pred)


# ============================================================
# 12. Evaluate Model
# ============================================================

accuracy = accuracy_score(y_test, y_pred)

f1 = f1_score(y_test, y_pred)

print("\nFinal Evaluation:")
print("Accuracy:", accuracy)
print("F1 Score:", f1)


# ============================================================
# 13. Predict a New Software Module
# ============================================================

new_module = pd.DataFrame({
    "LOC": [1400],
    "Code_Churn": [280],
    "Complexity": ["High"],
    "Language": ["Python"],
    "Project_Type": ["Web"]
})

prediction = model.predict(new_module)

print("\nNew Module Prediction:")

if prediction[0] == 1:
    print("The module is predicted to contain a defect.")
else:
    print("The module is predicted to be defect-free.")
