import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Software Dataset
# ==========================================

rng = np.random.default_rng(42)

n = 1000

data = pd.DataFrame({
    "LOC": rng.integers(100, 3000, n)
})

data["Complexity"] = (
    2 + 0.015 * data["LOC"]
    + rng.normal(0, 3, n)
)

defect_probability = (
    0.05 + 0.00015 * data["LOC"]
).clip(0, 0.8)

data["Defects"] = rng.binomial(
    1,
    defect_probability
)

# ==========================================
# 2. Calculate Correlations
# ==========================================

correlation_matrix = data.corr()

print("Correlation Matrix:")
print(correlation_matrix.round(3))

# ==========================================
# 3. Visualize Relationships
# ==========================================

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

sns.regplot(
    data=data,
    x="Complexity",
    y="Defects",
    logistic=True,
    y_jitter=0.05,
    ax=axes[0]
)

axes[0].set_title("Complexity vs Defects")

sns.regplot(
    data=data,
    x="LOC",
    y="Complexity",
    ax=axes[1]
)

axes[1].set_title("LOC vs Complexity")

plt.tight_layout()
plt.show()

# ==========================================
# 4. Control for LOC using Regression
# ==========================================

from sklearn.linear_model import LinearRegression

# Model 1: Complexity only
model_1 = LinearRegression()

model_1.fit(
    data[["Complexity"]],
    data["Defects"]
)

# Model 2: Complexity + LOC
model_2 = LinearRegression()

model_2.fit(
    data[["Complexity", "LOC"]],
    data["Defects"]
)

print("\nModel 1:")
print("Complexity coefficient:", model_1.coef_[0])

print("\nModel 2:")
print("Complexity coefficient:", model_2.coef_[0])
print("LOC coefficient:", model_2.coef_[1])
