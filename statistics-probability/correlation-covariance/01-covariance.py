import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Software Dataset
# ==========================================

data = pd.DataFrame({
    "Module": ["A", "B", "C", "D", "E"],
    "LOC": [100, 200, 300, 400, 500],
    "Complexity": [2, 4, 6, 8, 10]
})

print("Dataset:")
print(data)

# ==========================================
# 2. Calculate Means
# ==========================================

mean_loc = data["LOC"].mean()
mean_complexity = data["Complexity"].mean()

print("\nMeans")
print("Mean LOC:", mean_loc)
print("Mean Complexity:", mean_complexity)

# ==========================================
# 3. Calculate Sample Covariance
# ==========================================

covariance = data["LOC"].cov(data["Complexity"])

print("\nSample Covariance:")
print(covariance)

# ==========================================
# 4. Calculate Covariance Matrix
# ==========================================

covariance_matrix = data[
    ["LOC", "Complexity"]
].cov()

print("\nCovariance Matrix:")
print(covariance_matrix)

# ==========================================
# 5. Visualize Relationship
# ==========================================

sns.scatterplot(
    data=data,
    x="LOC",
    y="Complexity",
    s=100
)

plt.title("LOC vs Complexity")
plt.xlabel("Lines of Code")
plt.ylabel("Complexity")
plt.show()
