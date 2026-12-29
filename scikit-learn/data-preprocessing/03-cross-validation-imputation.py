import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression


# --------------------------------
# 1. Create a software defect dataset
# --------------------------------

data = {
    "LOC": [
        100, 150, 200, 250, 300,
        350, 400, 450, 500, 550,
        600, 650, 700, 750, 800,
        850, 900, 950, 1000, 1100,
        1200, 1300, 1400, 1500, 1600
    ],

    "Complexity": [
        2, 3, 4, np.nan, 5,
        6, 7, 8, 9, np.nan,
        10, 11, 12, 13, 14,
        15, 16, 17, 18, 19,
        20, np.nan, 22, 23, 24
    ],

    "Code_Churn": [
        5, 8, 10, 12, 15,
        18, np.nan, 22, 25, 28,
        30, 32, 35, 38, 40,
        42, 45, 48, 50, 55,
        58, 60, np.nan, 65, 70
    ],

    "Developers": [
        2, 3, 2, 4, 3,
        5, 4, np.nan, 3, 6,
        5, 4, 6, 5, 7,
        6, 7, 8, 6, 9,
        8, 7, 9, 10, 8
    ],

    "Defect": [
        0, 0, 0, 0, 0,
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        1, 1, 1, 1, 1,
        1, 1, 1, 1, 1
    ]
}

df = pd.DataFrame(data)


# --------------------------------
# 2. Explore missing values
# --------------------------------

print("Dataset:")
print(df)

print("\nMissing values:")
print(df.isna().sum())

print("\nMissing percentage:")
print(df.isna().mean() * 100)


# --------------------------------
# 3. Separate features and target
# --------------------------------

X = df.drop(columns=["Defect"])
y = df["Defect"]


# --------------------------------
# 4. Split data into train and test
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# --------------------------------
# 5. Define imputation strategies
# --------------------------------

strategies = [
    "mean",
    "median",
    "most_frequent"
]


# --------------------------------
# 6. Compare strategies using Cross Validation
# --------------------------------

results = []

for strategy in strategies:

    model = make_pipeline(
        SimpleImputer(strategy=strategy),
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    )

    scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=5,
        scoring="f1"
    )

    mean_score = scores.mean()
    std_score = scores.std()

    results.append({
        "Strategy": strategy,
        "Mean F1": mean_score,
        "Std F1": std_score
    })

    print(f"\nStrategy: {strategy}")
    print("F1 scores:", scores)
    print("Mean F1:", mean_score)
    print("Std F1:", std_score)


# --------------------------------
# 7. Display comparison table
# --------------------------------

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="Mean F1",
    ascending=False
)

print("\nFinal Comparison:")
print(results_df.to_string(index=False))


# --------------------------------
# 8. Select the best strategy
# --------------------------------

best_strategy = results_df.iloc[0]["Strategy"]

print("\nBest Imputation Strategy:", best_strategy)


# --------------------------------
# 9. Train the selected model
# --------------------------------

best_model = make_pipeline(
    SimpleImputer(strategy=best_strategy),
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

best_model.fit(X_train, y_train)


# --------------------------------
# 10. Evaluate on the untouched test set
# --------------------------------

from sklearn.metrics import accuracy_score, f1_score

y_pred = best_model.predict(X_test)

print("\nFinal Test Results:")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred))
