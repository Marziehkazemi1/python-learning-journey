import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Population parameters
mu = 200
sigma = 40

population_size = 100_000

# 2. Generate population
rng = np.random.default_rng(42)

population = rng.normal(
    loc=mu,
    scale=sigma,
    size=population_size
)

# 3. Sampling parameters
sample_size = 100
n_simulations = 10_000

# 4. Generate sampling distribution
sample_means = []

for _ in range(n_simulations):

    sample = rng.choice(
        population,
        size=sample_size,
        replace=False
    )

    sample_mean = np.mean(sample)

    sample_means.append(sample_mean)

sample_means = np.array(sample_means)

# 5. Calculate empirical statistics
empirical_mean = np.mean(sample_means)
empirical_std = np.std(sample_means, ddof=1)

# 6. Calculate theoretical statistics
theoretical_mean = mu
theoretical_se = sigma / np.sqrt(sample_size)

# 7. Display results
print("Theoretical Mean:", theoretical_mean)
print("Empirical Mean:", empirical_mean)

print("Theoretical Standard Error:", theoretical_se)
print("Empirical Standard Deviation:", empirical_std)

# 8. Visualize sampling distribution
plt.figure(figsize=(10, 6))

sns.histplot(
    sample_means,
    bins=50,
    stat="density",
    kde=True
)

plt.axvline(
    mu,
    linestyle="--",
    label="Population Mean"
)

plt.title("Sampling Distribution of the Sample Mean")
plt.xlabel("Sample Mean (ms)")
plt.ylabel("Density")
plt.legend()
plt.tight_layout()
plt.show()