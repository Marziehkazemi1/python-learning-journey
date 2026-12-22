import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from itertools import product
from math import exp

# -----------------------------
# 1. Create dataset
# -----------------------------

data = pd.DataFrame({
    "Dataset": [
        "KC1", "PC1", "JM1", "MC1", "CM1",
        "MW1", "PC3", "PC4", "KC3", "KC4"
    ],
    "CNN": [
        0.80, 0.75, 0.82, 0.70, 0.78,
        0.81, 0.77, 0.83, 0.79, 0.76
    ],
    "Transformer": [
        0.82, 0.78, 0.80, 0.74, 0.79,
        0.83, 0.79, 0.84, 0.81, 0.78
    ],
    "Hybrid": [
        0.85, 0.81, 0.84, 0.77, 0.82,
        0.85, 0.82, 0.86, 0.84, 0.81
    ]
})

models = ["CNN", "Transformer", "Hybrid"]

# -----------------------------
# 2. Descriptive statistics
# -----------------------------

print("Mean F1-score:")
print(data[models].mean())

print("\nStandard deviation:")
print(data[models].std())

# -----------------------------
# 3. Friedman test
# -----------------------------

n = len(data)
k = len(models)

ranks = data[models].rank(
    axis=1,
    ascending=False,
    method="average"
)

rank_sums = ranks.sum()

friedman_stat = (
    (12 / (n * k * (k + 1))) * (rank_sums ** 2).sum()
    - 3 * n * (k + 1)
)

# Chi-square approximation with 2 degrees of freedom
friedman_p = exp(-friedman_stat / 2)

print("\nFriedman statistic:", friedman_stat)
print("Friedman p-value:", friedman_p)

# -----------------------------
# 4. Paired permutation test
# -----------------------------

def paired_permutation_test(a, b):

    differences = np.array(a) - np.array(b)
    observed = abs(differences.mean())

    # All possible sign combinations
    signs = np.array(
        list(product([-1, 1], repeat=len(differences)))
    )

    permuted_means = np.abs(
        (signs * differences).mean(axis=1)
    )

    p_value = np.mean(permuted_means >= observed - 1e-12)

    return p_value


comparisons = [
    ("CNN", "Transformer"),
    ("CNN", "Hybrid"),
    ("Transformer", "Hybrid")
]

results = []

for model_a, model_b in comparisons:

    p = paired_permutation_test(
        data[model_a],
        data[model_b]
    )

    difference = (
        data[model_a] - data[model_b]
    ).mean()

    results.append({
        "Comparison": f"{model_a} vs {model_b}",
        "Mean Difference": difference,
        "P-value": p
    })

results = pd.DataFrame(results)

# -----------------------------
# 5. Holm correction
# -----------------------------

results = results.sort_values("P-value").reset_index(drop=True)

m = len(results)
adjusted = []

for i, p in enumerate(results["P-value"]):
    adjusted.append(min(1, (m - i) * p))

# Ensure adjusted p-values are monotonic
for i in range(1, m):
    adjusted[i] = max(adjusted[i], adjusted[i - 1])

results["Holm Adjusted P-value"] = adjusted
results["Significant"] = results["Holm Adjusted P-value"] < 0.05

print("\nPairwise comparisons:")
print(results)

# -----------------------------
# 6. Visualization
# -----------------------------

sns.barplot(data=data[models])
plt.title("Model Performance Comparison")
plt.ylabel("F1-score")
plt.show()
