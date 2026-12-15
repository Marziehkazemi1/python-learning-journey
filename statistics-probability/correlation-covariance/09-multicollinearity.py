import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Software Dataset
# ==========================================

rng = np.random.default_rng(42)

n = 200

loc = rng.integers(100, 2000, n)

complexity = (
    0.1 * loc + rng.normal(0, 5, n)
)

code_churn = rng.integers(10, 300, n)

test_coverage = rng.uniform(40, 100, n)

defects = (
    0.02 * complexity
    + 0.01 * code_churn
    - 0.03 * test_coverage
    + rng.normal(0, 2, n)
)

data = pd.DataFrame({
    "LOC": loc,
    "Complexity": complexity,
    "Code_Churn": code_churn,
    "Test_Coverage": test_coverage,
    "Defects": defects
})

print(data.head())

# ==========================================
# 2. Calculate Correlation Matrix
# ==========================================

correlation_matrix = data.drop(
    columns=["Defects"]
).corr()

print("\nCorrelation Matrix:")
print(correlation_matrix.round(3))

# ==========================================
# 3. Visualize Correlation Matrix
# ==========================================

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1,
    fmt=".2f"
)

plt.title("Feature Correlation Matrix")
plt.tight_layout()
plt.show()

# ==========================================
# 4. Calculate VIF
# ==========================================

from sklearn.linear_model import LinearRegression

features = data.drop(columns=["Defects"])

vif_results = []

for column in features.columns:

    X = features.drop(columns=[column])
    y = features[column]

    model = LinearRegression()
    model.fit(X, y)

    r_squared = model.score(X, y)

    vif = 1 / (1 - r_squared)

    vif_results.append({
        "Feature": column,
        "R_squared": r_squared,
        "VIF": vif
    })

vif_df = pd.DataFrame(vif_results)

print("\nVIF Results:")
print(vif_df.round(3))
