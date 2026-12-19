import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. Create Software Defect Prediction Dataset
# ==========================================

data = pd.DataFrame({
    "Dataset": [
        "KC1", "PC1", "JM1", "MC1", "CM1",
        "MW1", "PC3", "PC4", "KC3", "KC4"
    ],

    "CNN_F1": [
        0.80, 0.75, 0.82, 0.70, 0.78,
        0.81, 0.77, 0.83, 0.79, 0.76
    ],

    "Hybrid_F1": [
        0.84, 0.79, 0.85, 0.76, 0.82,
        0.84, 0.81, 0.86, 0.83, 0.80
    ]
})

print(data)

# ==========================================
# 2. Calculate Performance Difference
# ==========================================

data["Difference"] = (
    data["Hybrid_F1"] - data["CNN_F1"]
)

mean_cnn = data["CNN_F1"].mean()
mean_hybrid = data["Hybrid_F1"].mean()

mean_difference = data["Difference"].mean()

print("\nCNN Mean F1:", mean_cnn)
print("Hybrid Mean F1:", mean_hybrid)
print("Mean Difference:", mean_difference)

# ==========================================
# 3. Paired t-Test
# ==========================================

differences = data["Difference"].values

n = len(differences)

std_difference = differences.std(ddof=1)

standard_error = std_difference / np.sqrt(n)

t_statistic = mean_difference / standard_error

degrees_of_freedom = n - 1

# One-tailed test, alpha = 0.05, df = 9
critical_t = 1.833

print("\nT Statistic:", t_statistic)
print("Degrees of Freedom:", degrees_of_freedom)

# ==========================================
# 4. Statistical Decision
# ==========================================

alpha = 0.05

if t_statistic > critical_t:
    print("Reject H0")
    print("Evidence supports Hybrid model improvement")
else:
    print("Fail to reject H0")
    print("Not enough statistical evidence")

# ==========================================
# 5. Visualization
# ==========================================

plt.figure(figsize=(10, 5))

sns.barplot(
    data=data,
    x="Dataset",
    y="Difference"
)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.title("F1 Improvement of Hybrid Model")
plt.ylabel("Hybrid F1 - CNN F1")
plt.xlabel("Software Dataset")

plt.show()

# ==========================================
# 6. Compare Model Performance
# ==========================================

plt.figure(figsize=(10, 5))

sns.scatterplot(
    data=data,
    x="CNN_F1",
    y="Hybrid_F1"
)

plt.plot(
    [0.65, 0.90],
    [0.65, 0.90],
    linestyle="--"
)

plt.title("CNN vs Hybrid Model Performance")
plt.xlabel("CNN F1")
plt.ylabel("Hybrid F1")

plt.show()
