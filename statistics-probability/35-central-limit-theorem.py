import numpy as np
import matplotlib.pyplot as plt

# 1. Population parameters
lam = 1 / 200

population_mean = 1 / lam
population_std = 1 / lam

# 2. Simulation settings
rng = np.random.default_rng(42)

n_simulations = 10_000

sample_sizes = [5, 30, 100]

# 3. Generate a large population
population = rng.exponential(
    scale=1 / lam,
    size=500_000
)

# 4. Plot original population distribution
plt.figure(figsize=(10, 5))

plt.hist(
    population,
    bins=100,
    density=True,
    alpha=0.7
)

plt.title("Original Population Distribution")
plt.xlabel("API Response Time (ms)")
plt.ylabel("Density")
plt.grid(alpha=0.3)

plt.show()

# 5. Generate sampling distributions
sampling_means = {}

for n in sample_sizes:

    means = []

    for _ in range(n_simulations):

        sample = rng.choice(
            population,
            size=n,
            replace=True
        )

        sample_mean = np.mean(sample)

        means.append(sample_mean)

    sampling_means[n] = np.array(means)

# 6. Plot sampling distributions
fig, axes = plt.subplots(
    1,
    3,
    figsize=(15, 5)
)

for ax, n in zip(axes, sample_sizes):

    ax.hist(
        sampling_means[n],
        bins=50,
        density=True,
        alpha=0.7
    )

    ax.axvline(
        population_mean,
        linestyle="--",
        label="Population Mean"
    )

    ax.set_title(f"Sample Size = {n}")
    ax.set_xlabel("Sample Mean")
    ax.set_ylabel("Density")
    ax.legend()
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# 7. Compare empirical and theoretical standard errors
for n in sample_sizes:

    empirical_se = np.std(sampling_means[n])

    theoretical_se = population_std / np.sqrt(n)

    print(f"\nSample Size: {n}")

    print("Empirical SE:", empirical_se)

    print("Theoretical SE:", theoretical_se)
