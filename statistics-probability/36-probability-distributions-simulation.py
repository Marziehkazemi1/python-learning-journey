import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. General Settings
# ==========================================

rng = np.random.default_rng(42)

n_samples = 100_000

sns.set_theme(style="whitegrid")


# ==========================================
# 2. Simulate Probability Distributions
# ==========================================

# 1. Bernoulli Distribution
p_bernoulli = 0.3

bernoulli_samples = rng.binomial(
    n=1,
    p=p_bernoulli,
    size=n_samples
)


# 2. Binomial Distribution
n_binomial = 10
p_binomial = 0.3

binomial_samples = rng.binomial(
    n=n_binomial,
    p=p_binomial,
    size=n_samples
)


# 3. Poisson Distribution
lambda_poisson = 4

poisson_samples = rng.poisson(
    lam=lambda_poisson,
    size=n_samples
)


# 4. Uniform Distribution
low = 0
high = 10

uniform_samples = rng.uniform(
    low=low,
    high=high,
    size=n_samples
)


# 5. Normal Distribution
mu = 100
sigma = 15

normal_samples = rng.normal(
    loc=mu,
    scale=sigma,
    size=n_samples
)


# 6. Standard Normal Distribution
standard_normal_samples = rng.normal(
    loc=0,
    scale=1,
    size=n_samples
)


# 7. Exponential Distribution
lambda_exponential = 0.5

exponential_samples = rng.exponential(
    scale=1 / lambda_exponential,
    size=n_samples
)


# ==========================================
# 3. Organize Distributions
# ==========================================

distributions = {
    "Bernoulli": {
        "samples": bernoulli_samples,
        "discrete": True,
        "mean": p_bernoulli,
        "std": np.sqrt(p_bernoulli * (1 - p_bernoulli))
    },

    "Binomial": {
        "samples": binomial_samples,
        "discrete": True,
        "mean": n_binomial * p_binomial,
        "std": np.sqrt(
            n_binomial * p_binomial * (1 - p_binomial)
        )
    },

    "Poisson": {
        "samples": poisson_samples,
        "discrete": True,
        "mean": lambda_poisson,
        "std": np.sqrt(lambda_poisson)
    },

    "Uniform": {
        "samples": uniform_samples,
        "discrete": False,
        "mean": (low + high) / 2,
        "std": (high - low) / np.sqrt(12)
    },

    "Normal": {
        "samples": normal_samples,
        "discrete": False,
        "mean": mu,
        "std": sigma
    },

    "Standard Normal": {
        "samples": standard_normal_samples,
        "discrete": False,
        "mean": 0,
        "std": 1
    },

    "Exponential": {
        "samples": exponential_samples,
        "discrete": False,
        "mean": 1 / lambda_exponential,
        "std": 1 / lambda_exponential
    }
}


# ==========================================
# 4. Calculate Empirical Statistics
# ==========================================

results = []

for name, info in distributions.items():

    samples = info["samples"]

    results.append({
        "Distribution": name,
        "Empirical Mean": np.mean(samples),
        "Theoretical Mean": info["mean"],
        "Empirical Std": np.std(samples),
        "Theoretical Std": info["std"]
    })


results_df = pd.DataFrame(results)

print("\nDistribution Statistics")
print("=======================")

print(results_df.round(3).to_string(index=False))


# ==========================================
# 5. Visualize Distributions with Seaborn
# ==========================================

fig, axes = plt.subplots(
    4,
    2,
    figsize=(14, 18)
)

axes = axes.flatten()

for ax, (name, info) in zip(axes, distributions.items()):

    samples = info["samples"]

    if info["discrete"]:

        sns.histplot(
            x=samples,
            discrete=True,
            stat="probability",
            ax=ax
        )

    else:

        sns.histplot(
            x=samples,
            bins=60,
            stat="density",
            kde=True,
            ax=ax
        )

    ax.set_title(name)
    ax.set_xlabel("Value")
    ax.set_ylabel(
        "Probability" if info["discrete"] else "Density"
    )

    ax.grid(alpha=0.3)


# Hide the unused eighth subplot
axes[-1].set_visible(False)

plt.suptitle(
    "Simulation of Probability Distributions",
    fontsize=16
)

plt.tight_layout()
plt.show()
