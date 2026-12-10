import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

# -------------------------------
# 1. Discrete Random Variable
# -------------------------------

# Number of bugs in a software module
bug_counts = [0, 1, 2, 3]

probabilities = [0.4, 0.3, 0.2, 0.1]

n_simulations = 100_000

discrete_samples = rng.choice(
    bug_counts,
    size=n_simulations,
    p=probabilities
)

print("Discrete Distribution")
print("P(X = 2):", np.mean(discrete_samples == 2))
print("P(X >= 1):", np.mean(discrete_samples >= 1))


# -------------------------------
# 2. Continuous Random Variable
# -------------------------------

# API response time between 0 and 10 ms

continuous_samples = rng.uniform(
    low=0,
    high=10,
    size=n_simulations
)

print("\nContinuous Distribution")

# Probability of response time between 2 and 5
interval_probability = np.mean(
    (continuous_samples >= 2) &
    (continuous_samples <= 5)
)

print("P(2 <= X <= 5):", interval_probability)

# Probability of an exact value
exact_probability = np.mean(continuous_samples == 3)

print("P(X = 3):", exact_probability)


# -------------------------------
# 3. Visualization
# -------------------------------

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Discrete distribution
axes[0].hist(
    discrete_samples,
    bins=np.arange(-0.5, 4.5, 1),
    density=True,
    edgecolor="black"
)

axes[0].set_title("Discrete Distribution")
axes[0].set_xlabel("Number of Bugs")
axes[0].set_ylabel("Probability")
axes[0].set_xticks(bug_counts)

# Continuous distribution
axes[1].hist(
    continuous_samples,
    bins=30,
    density=True,
    edgecolor="black"
)

axes[1].set_title("Continuous Distribution")
axes[1].set_xlabel("API Response Time (ms)")
axes[1].set_ylabel("Density")

plt.tight_layout()
plt.show()
