import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Synthetic Software Dataset
# ==========================================

rng = np.random.default_rng(42)

n = 1000

loc = rng.integers(100, 2000, n)

complexity = (
    2 + 0.015 * loc + rng.normal(0, 3, n)
)

defect_probability = (
    0.05 + 0.00015 * loc
)

defect_probability = np.clip(
    defect_probability, 0, 0.8
)

defects = rng.binomial(
    1, defect_probability
)

data = pd.DataFrame({
    "LOC": loc,
    "Complexity": complexity,
    "Defects": defects
})

print(data.head())

# ==========================================
# 2. Calculate Correlations
# ==========================================

correlation_matrix = data.corr()

print("\nCorrelation Matrix:")
print(correlation_matrix.round(3))

# ==========================================
# 3. Visualize Complexity vs Defects
# ==========================================

sns.regplot(
    data=data,
    x="Complexity",
    y="Defects",
    logistic=False,
    scatter_kws={"alpha": 0.3}
)

plt.title("Complexity vs Defects")
plt.show()

# ==========================================
# 4. Visualize LOC vs Complexity
# ==========================================

sns.regplot(
    data=data,
    x="LOC",
    y="Complexity",
    scatter_kws={"alpha": 0.3}
)

plt.title("LOC vs Complexity")
plt.show()

# ==========================================
# 5. Compare Defect Rates by LOC Group
# ==========================================

data["LOC_Group"] = pd.qcut(
    data["LOC"],
    q=4,
    labels=["Low", "Medium", "High", "Very High"]
)

defect_rates = data.groupby(
    "LOC_Group",
    observed=True
)["Defects"].mean()

print("\nDefect Rates by LOC Group:")
print(defect_rates)
