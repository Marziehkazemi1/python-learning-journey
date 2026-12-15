import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Software Dataset
# ==========================================

data = pd.DataFrame({
    "Module": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "Complexity": [2, 4, 6, 8, 10, 12, 14, 16],
    "Defects": [1, 2, 2, 5, 6, 8, 11, 15]
})

print(data)

# ==========================================
# 2. Calculate Pearson Correlation
# ==========================================

pearson_corr = data["Complexity"].corr(
    data["Defects"],
    method="pearson"
)

# ==========================================
# 3. Calculate Spearman Correlation
# ==========================================

spearman_corr = data["Complexity"].corr(
    data["Defects"],
    method="spearman"
)

print("\nPearson:", pearson_corr)
print("Spearman:", spearman_corr)

# ==========================================
# 4. Convert Values to Ranks
# ==========================================

data["Complexity_Rank"] = data["Complexity"].rank()
data["Defects_Rank"] = data["Defects"].rank()

print("\nRanked Data:")
print(data)

# ==========================================
# 5. Visualize Relationship
# ==========================================

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.scatterplot(
    data=data,
    x="Complexity",
    y="Defects",
    ax=axes[0]
)

axes[0].set_title("Original Values")

sns.scatterplot(
    data=data,
    x="Complexity_Rank",
    y="Defects_Rank",
    ax=axes[1]
)

axes[1].set_title("Rank Values")

plt.tight_layout()
plt.show()
