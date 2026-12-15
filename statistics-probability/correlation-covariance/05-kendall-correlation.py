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
# 2. Calculate Kendall Correlation
# ==========================================

kendall_corr = data["Complexity"].corr(
    data["Defects"],
    method="kendall"
)

print("\nKendall Correlation:", kendall_corr)

# ==========================================
# 3. Compare Correlation Methods
# ==========================================

correlation_results = pd.DataFrame({
    "Method": ["Pearson", "Spearman", "Kendall"],
    "Correlation": [
        data["Complexity"].corr(data["Defects"], method="pearson"),
        data["Complexity"].corr(data["Defects"], method="spearman"),
        data["Complexity"].corr(data["Defects"], method="kendall")
    ]
})

print("\nCorrelation Comparison:")
print(correlation_results)

# ==========================================
# 4. Visualize Correlation
# ==========================================

sns.barplot(
    data=correlation_results,
    x="Method",
    y="Correlation"
)

plt.title("Correlation Method Comparison")
plt.ylim(-1, 1)
plt.show()
