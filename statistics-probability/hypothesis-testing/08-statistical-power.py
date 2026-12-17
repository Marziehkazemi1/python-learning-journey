import numpy as np
import math
import matplotlib.pyplot as plt

# ==========================================
# 1. Settings
# ==========================================

rng = np.random.default_rng(42)

alpha = 0.05
n_experiments = 5000

true_mean_a = 0.80
true_mean_b = 0.85

std_a = 0.04
std_b = 0.04

sample_sizes = [10, 20, 30, 50, 100]

# ==========================================
# 2. Calculate Statistical Power
# ==========================================

powers = []

for sample_size in sample_sizes:

    rejected_h0 = 0

    for _ in range(n_experiments):

        model_a = rng.normal(
            true_mean_a,
            std_a,
            sample_size
        )

        model_b = rng.normal(
            true_mean_b,
            std_b,
            sample_size
        )

        observed_diff = model_b.mean() - model_a.mean()

        pooled_variance = (
            model_a.var(ddof=1) +
            model_b.var(ddof=1)
        ) / 2

        standard_error = np.sqrt(
            pooled_variance *
            (1 / sample_size + 1 / sample_size)
        )

        z_score = observed_diff / standard_error

        p_value = math.erfc(
            abs(z_score) / np.sqrt(2)
        )

        if p_value <= alpha:
            rejected_h0 += 1

    power = rejected_h0 / n_experiments

    powers.append(power)

    print(
        f"Sample Size: {sample_size}, "
        f"Statistical Power: {power:.3f}"
    )

# ==========================================
# 3. Visualization
# ==========================================

plt.figure(figsize=(9, 5))

plt.plot(
    sample_sizes,
    powers,
    marker="o"
)

plt.axhline(
    y=0.80,
    linestyle="--",
    label="Target Power = 80%"
)

plt.xlabel("Sample Size per Model")
plt.ylabel("Statistical Power")
plt.title("Effect of Sample Size on Statistical Power")

plt.ylim(0, 1)
plt.grid(True)
plt.legend()

plt.show()
