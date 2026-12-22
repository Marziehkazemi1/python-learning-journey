import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Original significance level
alpha = 0.05

# Number of pairwise comparisons
n_models = 5

n_comparisons = n_models * (n_models - 1) // 2

# Bonferroni correction
adjusted_alpha = alpha / n_comparisons

# Hypothetical p-values from model comparisons
p_values = np.array([
    0.001,
    0.008,
    0.020,
    0.040,
    0.003,
    0.015,
    0.060,
    0.010,
    0.030,
    0.200
])

results = pd.DataFrame({
    "Comparison": range(1, 11),
    "P_Value": p_values
})

results["Significant_Original"] = (
    results["P_Value"] < alpha
)

results["Significant_Bonferroni"] = (
    results["P_Value"] < adjusted_alpha
)

print("Number of comparisons:", n_comparisons)
print("Adjusted alpha:", adjusted_alpha)
print(results)

# Visualize p-values and thresholds
plt.figure(figsize=(10, 5))

plt.bar(
    results["Comparison"],
    results["P_Value"]
)

plt.axhline(
    alpha,
    linestyle="--",
    label="Original alpha = 0.05"
)

plt.axhline(
    adjusted_alpha,
    linestyle="--",
    label="Bonferroni alpha = 0.005"
)

plt.xlabel("Model Comparison")
plt.ylabel("P-value")
plt.title("Multiple Comparisons Problem")
plt.legend()
plt.show()
