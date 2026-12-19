import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. Model Performance Information
# ==========================================

mean_f1 = 0.85
std = 0.10
sample_size = 100

# ==========================================
# 2. Calculate Standard Error
# ==========================================

standard_error = std / np.sqrt(sample_size)

print("Standard Error:", standard_error)

# ==========================================
# 3. Confidence Levels and Z Values
# ==========================================

confidence_levels = {
    "90%": 1.645,
    "95%": 1.960,
    "99%": 2.576
}

# ==========================================
# 4. Calculate Confidence Intervals
# ==========================================

results = []

for confidence, z_value in confidence_levels.items():

    margin_of_error = z_value * standard_error

    lower_bound = mean_f1 - margin_of_error
    upper_bound = mean_f1 + margin_of_error

    results.append({
        "Confidence Level": confidence,
        "Lower Bound": lower_bound,
        "Upper Bound": upper_bound,
        "Margin of Error": margin_of_error,
        "Width": upper_bound - lower_bound
    })

results_df = pd.DataFrame(results)

print("\nConfidence Intervals:")
print(results_df.round(4))

# ==========================================
# 5. Visualize Confidence Intervals
# ==========================================

plt.figure(figsize=(10, 5))

for i, row in results_df.iterrows():

    plt.plot(
        [row["Lower Bound"], row["Upper Bound"]],
        [i, i],
        marker="o",
        linewidth=3,
        label=row["Confidence Level"]
    )

plt.axvline(
    mean_f1,
    color="black",
    linestyle="--",
    label="Mean F1"
)

plt.yticks(
    range(len(results_df)),
    results_df["Confidence Level"]
)

plt.xlabel("F1 Score")
plt.ylabel("Confidence Level")
plt.title("Confidence Interval Width Comparison")

plt.legend()
plt.grid(alpha=0.3)
plt.show()
