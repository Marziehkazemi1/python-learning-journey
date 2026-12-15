import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Software Dataset
# ==========================================

data = pd.DataFrame({
    "Module": list("ABCDEFGH"),
    "Complexity": [2, 4, 6, 8, 10, 12, 14, 16],
    "Defects": [1, 2, 3, 5, 7, 8, 11, 14],
    "Test_Coverage": [95, 90, 85, 80, 75, 65, 55, 45]
})

print(data)

# ==========================================
# 2. Calculate Correlations
# ==========================================

positive_corr = data["Complexity"].corr(
    data["Defects"]
)

negative_corr = data["Complexity"].corr(
    data["Test_Coverage"]
)

print("\nPositive Correlation:", positive_corr)
print("Negative Correlation:", negative_corr)

# ==========================================
# 3. Visualize Positive Correlation
# ==========================================

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.regplot(
    data=data,
    x="Complexity",
    y="Defects",
    ax=axes[0]
)

axes[0].set_title("Positive Correlation")

# ==========================================
# 4. Visualize Negative Correlation
# ==========================================

sns.regplot(
    data=data,
    x="Complexity",
    y="Test_Coverage",
    ax=axes[1]
)

axes[1].set_title("Negative Correlation")

plt.tight_layout()
plt.show()
