import numpy as np
import matplotlib.pyplot as plt
import math

rng = np.random.default_rng(42)

alpha = 0.05
n_experiments = 5000
sample_size = 10

type_2_errors = 0

for _ in range(n_experiments):

    # H0 is actually false
    # Model A true mean = 0.80
    # Model B true mean = 0.85

    model_a = rng.normal(0.80, 0.04, sample_size)
    model_b = rng.normal(0.85, 0.04, sample_size)

    observed_diff = model_b.mean() - model_a.mean()

    pooled_variance = (
        model_a.var(ddof=1) + model_b.var(ddof=1)
    ) / 2

    standard_error = np.sqrt(
        pooled_variance * (1 / sample_size + 1 / sample_size)
    )

    z_score = observed_diff / standard_error

    p_value = math.erfc(abs(z_score) / np.sqrt(2))

    # Type II Error
    if p_value > alpha:
        type_2_errors += 1

beta = type_2_errors / n_experiments

power = 1 - beta

print("Type II Errors:", type_2_errors)
print("Beta:", beta)
print("Statistical Power:", power)

plt.figure(figsize=(8, 5))

plt.bar(
    ["Beta (Type II Error)", "Power"],
    [beta, power]
)

plt.ylabel("Probability")
plt.title("Type II Error and Statistical Power")
plt.ylim(0, 1)

plt.show()