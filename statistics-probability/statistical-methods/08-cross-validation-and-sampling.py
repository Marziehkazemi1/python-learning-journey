import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import make_classification
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.ensemble import RandomForestClassifier

# --------------------------------
# 1. Create a population dataset
# --------------------------------

X_population, y_population = make_classification(
    n_samples=5000,
    n_features=10,
    n_informative=6,
    n_redundant=2,
    weights=[0.8, 0.2],
    random_state=42
)

print("Population size:", len(X_population))

# --------------------------------
# 2. Sampling: select 1000 modules
# --------------------------------

rng = np.random.default_rng(42)

sample_indices = rng.choice(
    len(X_population),
    size=1000,
    replace=False
)

X_sample = X_population[sample_indices]
y_sample = y_population[sample_indices]

print("Sample size:", len(X_sample))

print("Population defect rate:", y_population.mean())
print("Sample defect rate:", y_sample.mean())

# --------------------------------
# 3. Create the machine learning model
# --------------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# --------------------------------
# 4. Create 5-fold cross-validation
# --------------------------------

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# --------------------------------
# 5. Evaluate model using cross-validation
# --------------------------------

accuracy_scores = cross_val_score(
    model,
    X_sample,
    y_sample,
    cv=cv,
    scoring="accuracy"
)

f1_scores = cross_val_score(
    model,
    X_sample,
    y_sample,
    cv=cv,
    scoring="f1"
)

# --------------------------------
# 6. Show results
# --------------------------------

results = pd.DataFrame({
    "Fold": [1, 2, 3, 4, 5],
    "Accuracy": accuracy_scores,
    "F1": f1_scores
})

print(results)

print("\nMean Accuracy:", accuracy_scores.mean())
print("Mean F1:", f1_scores.mean())
print("F1 Standard Deviation:", f1_scores.std())

# --------------------------------
# 7. Visualize the results
# --------------------------------

sns.barplot(data=results, x="Fold", y="F1")

plt.title("5-Fold Cross-Validation: F1 Score")
plt.ylabel("F1 Score")
plt.ylim(0, 1)
plt.show()
