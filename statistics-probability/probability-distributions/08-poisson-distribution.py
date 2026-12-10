import numpy as np
import matplotlib.pyplot as plt
from math import factorial, exp

# 1. Define Poisson parameter
lambda_rate = 3
k = 2

# 2. Calculate theoretical probability
theoretical_probability = (
    exp(-lambda_rate) *
    (lambda_rate ** k) /
    factorial(k)
)

print("Theoretical probability:", theoretical_probability)

# 3. Generate random Poisson samples
rng = np.random.default_rng(42)

n_simulations = 100_000

samples = rng.poisson(
    lam=lambda_rate,
    size=n_simulations
)

# 4. Calculate empirical probability
empirical_probability = np.mean(samples == k)

print("Empirical probability:", empirical_probability)

# 5. Calculate theoretical mean and variance
theoretical_mean = lambda_rate
theoretical_variance = lambda_rate

# 6. Calculate empirical mean and variance
empirical_mean = np.mean(samples)
empirical_variance = np.var(samples)

print("\nTheoretical mean:", theoretical_mean)
print("Empirical mean:", empirical_mean)

print("\nTheoretical variance:", theoretical_variance)
print("Empirical variance:", empirical_variance)

# 7. Calculate PMF for possible outcomes
values = np.arange(0, 15)

probabilities = np.array([
    exp(-lambda_rate) *
    (lambda_rate ** x) /
    factorial(x)
    for x in values
])

# 8. Visualize Poisson distribution
plt.bar(values, probabilities, width=0.7)

plt.xlabel("Number of Errors")
plt.ylabel("Probability")
plt.title("Poisson Distribution")

plt.xticks(values)
plt.grid(axis="y", alpha=0.3)
plt.show()
