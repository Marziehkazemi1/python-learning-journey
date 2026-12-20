import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Sample Data
# ==========================================

rng = np.random.default_rng(42)

f1_scores = rng.normal(
    loc=0.80,
    scale=0.10,
    size=25
)

# ==========================================
# 2. Calculate Sample Statistics
# ==========================================

sample_mean = np.mean(f1_scores)

sample_std = np.std(
    f1_scores,
    ddof=1
)

sample_size = len(f1_scores)

print("Sample Mean:", sample_mean)
print("Sample Standard Deviation:", sample_std)
print("Sample Size:", sample_size)

# ==========================================
# 3. Calculate Standard Error
# ==========================================

standard_error = sample_std / np.sqrt(sample_size)

# ==========================================
# 4. Calculate 95% Confidence Interval
# ==========================================

t_critical = 2.064  # 95% CI, df = 24

margin_of_error = t_critical * standard_error

lower_bound = sample_mean - margin_of_error
upper_bound = sample_mean + margin_of_error

print("\nStandard Error:", standard_error)
print("Margin of Error:", margin_of_error)

print("95% Confidence Interval:")
print(lower_bound, upper_bound)

# ==========================================
# 5. Visualize
# ==========================================

plt.figure(figsize=(10, 5))

plt.hist(
    f1_scores,
    bins=8,
    color="skyblue",
    edgecolor="black"
)

plt.axvline(
    sample_mean,
    color="red",
    linestyle="--",
    label="Sample Mean"
)

plt.axvline(
    lower_bound,
    color="green",
    linestyle="--",
    label="CI Lower Bound"
)

plt.axvline(
    upper_bound,
    color="green",
    linestyle="--",
    label="CI Upper Bound"
)

plt.xlabel("F1 Score")
plt.ylabel("Frequency")

plt.title("95% Confidence Interval for Mean F1")

plt.legend()
plt.show()
