import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. Model Performance
# ==========================================

mean_f1 = 0.80
std = 0.10
sample_sizes = [25, 100, 400]

# ==========================================
# 2. Calculate Confidence Intervals
# ==========================================

results = []

z = 1.96

for n in sample_sizes:

    se = std / np.sqrt(n)

    margin_of_error = z * se

    lower = mean_f1 - margin_of_error
    upper = mean_f1 + margin_of_error

    results.append({
        "Sample Size": n,
        "Standard Error": se,
        "Margin of Error": margin_of_error,
        "Lower Bound": lower,
        "Upper Bound": upper
    })

results_df = pd.DataFrame(results)

print(results_df.round(4))

# ==========================================
# 3. Visualize Confidence Intervals
# ==========================================

plt.figure(figsize=(10, 5))

for i, row in results_df.iterrows():

    plt.plot(
        [row["Lower Bound"], row["Upper Bound"]],
        [i, i],
        marker="o",
        linewidth=3
    )

plt.axvline(
    mean_f1,
    color="black",
    linestyle="--",
    label="Mean F1"
)

plt.yticks(
    range(len(results_df)),
    results_df["Sample Size"]
)

plt.xlabel("F1 Score")
plt.ylabel("Sample Size")

plt.title("Sample Size and Confidence Interval")

plt.legend()
plt.grid(alpha=0.3)

plt.show()
