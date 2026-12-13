import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. Generate Population
# ==========================================

rng = np.random.default_rng(42)

population_size = 100_000

mu = 200
sigma = 40

population = rng.normal(
    loc=mu,
    scale=sigma,
    size=population_size
)

true_mean = population.mean()

# ==========================================
# 2. Draw One Sample
# ==========================================

sample_size = 100

sample = rng.choice(
    population,
    size=sample_size,
    replace=True
)

sample_mean = sample.mean()

# ==========================================
# 3. Calculate Standard Error
# ==========================================

# We assume population standard deviation is known.
standard_error = sigma / np.sqrt(sample_size)

# ==========================================
# 4. Calculate 95% Confidence Interval
# ==========================================

z_critical = 1.96

margin_of_error = z_critical * standard_error

lower_bound = sample_mean - margin_of_error
upper_bound = sample_mean + margin_of_error

print("True Population Mean:", true_mean)
print("Sample Mean:", sample_mean)
print("Standard Error:", standard_error)
print("Margin of Error:", margin_of_error)

print(
    f"95% Confidence Interval: "
    f"[{lower_bound:.2f}, {upper_bound:.2f}]"
)

# ==========================================
# 5. Repeat Sampling to Study Coverage
# ==========================================

n_simulations = 5000

covered_intervals = 0

for _ in range(n_simulations):

    current_sample = rng.choice(
        population,
        size=sample_size,
        replace=True
    )

    current_mean = current_sample.mean()

    current_lower = current_mean - margin_of_error
    current_upper = current_mean + margin_of_error

    if current_lower <= true_mean <= current_upper:
        covered_intervals += 1

coverage_rate = covered_intervals / n_simulations

print("\nSimulation Results")
print("Number of Simulations:", n_simulations)
print("Coverage Rate:", coverage_rate)
