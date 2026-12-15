import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Software Dataset
# ==========================================

data = pd.DataFrame({
    "Module": list("ABCDEFGHIJ"),
    "LOC": [100, 150, 200, 250, 300, 350, 400, 450, 500, 550],
    "Complexity": [2, 3, 5, 6, 8, 9, 11, 12, 14, 16],
    "Code_Churn": [10, 15, 20, 25, 30, 35, 40, 45, 50, 60],
    "Test_Coverage": [95, 92, 90, 88, 85, 82, 78, 75, 70, 65],
    "Defects": [1, 2, 2, 3, 4, 5, 7, 8, 10, 13]
})

print(data)

# ==========================================
# 2. Calculate Correlation Matrix
# ==========================================

correlation_matrix = data.drop(
    columns=["Module"]
).corr(method="pearson")

print("\nCorrelation Matrix:")
print(correlation_matrix.round(2))

# ==========================================
# 3. Visualize Correlation Matrix
# ==========================================

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    linewidths=0.5
)

plt.title("Software Metrics Correlation Matrix")
plt.tight_layout()
plt.show()

# ==========================================
# 4. Extract Correlations with Defects
# ==========================================

defect_correlations = correlation_matrix["Defects"].drop(
    "Defects"
)

print("\nCorrelation with Defects:")
print(defect_correlations.sort_values(ascending=False))
