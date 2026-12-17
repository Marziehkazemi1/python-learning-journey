import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Sample Data
# ==========================================

rng = np.random.default_rng(42)

sample = rng.normal(
    loc=215,
    scale=30,
    size=30
)

# ==========================================
# 2. Define Hypothesis
# ==========================================

hypothesized_mean = 200
alpha = 0.05

# ==========================================
# 3. Calculate Sample Statistics
# ==========================================

sample_mean = sample.mean()

sample_std = sample.std(ddof=1)

sample_size = len(sample)

standard_error = sample_std / np.sqrt(sample_size)

# ==========================================
# 4. Calculate t Statistic
# ==========================================

t_statistic = (
    sample_mean - hypothesized_mean
) / standard_error

degrees_of_freedom = sample_size - 1

# Critical value for two-tailed t-test,
# alpha = 0.05 and df = 29
critical_t = 2.045

# ==========================================
# 5. Make Decision
# ==========================================

print("Sample Mean:", sample_mean)
print("Sample Standard Deviation:", sample_std)
print("Standard Error:", standard_error)
print("T Statistic:", t_statistic)
print("Degrees of Freedom:", degrees_of_freedom)

if abs(t_statistic) > critical_t:
    print("Reject H0: Significant difference")
else:
    print("Fail to reject H0: Not enough evidence")

# ==========================================
# 6. Visualization
# ==========================================

plt.figure(figsize=(8, 5))

plt.hist(
    sample,
    bins=10,
    edgecolor="black"
)

plt.axvline(
    hypothesized_mean,
    linestyle="--",
    label="Hypothesized Mean = 200"
)

plt.axvline(
    sample_mean,
    linestyle="-",
    label=f"Sample Mean = {sample_mean:.2f}"
)

plt.xlabel("Test Execution Time (ms)")
plt.ylabel("Frequency")
plt.title("One-Sample t-Test Example")

plt.legend()
plt.show()
