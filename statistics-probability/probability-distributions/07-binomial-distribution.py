import numpy as np
import matplotlib.pyplot as plt
from math import comb

# 1. Define binomial parameters
n = 10
p = 0.2
k = 3

# 2. Calculate theoretical probability
theoretical_probability = (
    comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
)

print("Theoretical probability:", theoretical_probability)

# 3. Simulate binomial experiments
rng = np.random.default_rng(42)

n_simulations = 100_000

samples = rng.binomial(
    n=n,
    p=p,
    size=n_simulations
)

# 4. Calculate empirical probability
empirical_probability = np.mean(samples == k)

print("Empirical probability:", empirical_probability)

# 5. Calculate theoretical mean and variance
theoretical_mean = n * p
theoretical_variance = n * p * (1 - p)

# 6. Calculate empirical mean and variance
empirical_mean = np.mean(samples)
empirical_variance = np.var(samples)

print("\nTheoretical mean:", theoretical_mean)
print("Empirical mean:", empirical_mean)

print("\nTheoretical variance:", theoretical_variance)
print("Empirical variance:", empirical_variance)

# 7. Calculate PMF for all possible outcomes
values = np.arange(n + 1)

probabilities = np.array([
    comb(n, x) * (p ** x) * ((1 - p) ** (n - x))
    for x in values
])

# 8. Visualize binomial distribution
plt.bar(values, probabilities, width=0.7)

plt.xlabel("Number of Failures")
plt.ylabel("Probability")
plt.title("Binomial Distribution")

plt.xticks(values)
plt.grid(axis="y", alpha=0.3)
plt.show()
