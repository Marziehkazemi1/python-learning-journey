import numpy as np

rng = np.random.default_rng(42)

true_mean = 0.82
population_std = 0.10

n_experiments = 100
sample_size = 30

confidence_level = 0.95
z_value = 1.96

covered = 0

for _ in range(n_experiments):

    sample = rng.normal(
        true_mean,
        population_std,
        sample_size
    )

    sample_mean = sample.mean()

    standard_error = population_std / np.sqrt(sample_size)

    margin_of_error = z_value * standard_error

    lower = sample_mean - margin_of_error
    upper = sample_mean + margin_of_error

    if lower <= true_mean <= upper:
        covered += 1

coverage = covered / n_experiments

print("Number of covered intervals:", covered)
print("Coverage:", coverage)
