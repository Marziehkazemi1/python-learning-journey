import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Software Dataset
# ==========================================

data = pd.DataFrame({
    "LOC": [100, 200, 300, 400, 500, 600],
    "Complexity": [3, 5, 7, 12, 15, 18],
    "Defects": [1, 2, 2, 5, 7, 8],
    "Changes": [2, 3, 4, 7, 9, 12]
})

print("Dataset:")
print(data)

# ==========================================
# 2. Calculate Correlation
# ==========================================

correlation = data["LOC"].corr(data["Defects"])

print("\nLOC vs Defects Correlation:")
print(correlation)

# ==========================================
# 3. Calculate Correlation Matrix
# ==========================================

correlation_matrix = data.corr()

print("\nCorrelation Matrix:")
print(correlation_matrix)

# ==========================================
# 4. Visualize Correlation Matrix
# ==========================================

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title("Software Metrics Correlation Matrix")
plt.show()

# ==========================================
# 5. Scatter Plot
# ==========================================

sns.scatterplot(
    data=data,
    x="LOC",
    y="Defects",
    s=100
)

plt.title("LOC vs Defects")
plt.show()
