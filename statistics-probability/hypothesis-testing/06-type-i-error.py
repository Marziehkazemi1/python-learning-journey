import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

# Significance level
alpha = 0.05

# Number of experiments
n_experiments = 5000

# Sample size of each group
sample_size = 30

type_1_errors = 0

for _ in range(n_experiments):

    # H0 is actually true:
    # Both groups have the same population mean

    model_a = rng.normal(0.80, 0.04, sample_size)
    model_b = rng.normal(0.80, 0.04, sample_size)

    # Difference between sample means
    observed_diff = model_b.mean() - model_a.mean()

    # Standard error under equal population variance
    pooled_variance = (
        model_a.var(ddof=1) + model_b.var(ddof=1)
    ) / 2

    standard_error = np.sqrt(
        pooled_variance * (1 / sample_size + 1 / sample_size)
    )

    # Test statistic
    z_score = observed_diff / standard_error

    # Approximate two-sided p-value
    p_value = 2 * (1 - 0.5 * (
        1 + np.math.erf(abs(z_score) / np.sqrt(2))
    ))

    # Check Type I Error
    if p_value <= alpha:
        type_1_errors += 1

# Empirical Type I Error Rate
error_rate = type_1_errors / n_experiments

print("Number of experiments:", n_experiments)
print("Type I Errors:", type_1_errors)
print("Empirical error rate:", error_rate)
print("Expected alpha:", alpha)

# Visualization
plt.figure(figsize=(8, 5))

plt.bar(
    ["Expected Alpha", "Observed Error Rate"],
    [alpha, error_rate]
)

plt.ylabel("Probability")
plt.title("Type I Error Simulation")
plt.ylim(0, max(0.1, error_rate + 0.02))

plt.show()