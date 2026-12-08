import numpy as np
import matplotlib.pyplot as plt

# 1. Probability of test failure
p = 0.2

# 2. Generate random Bernoulli samples
rng = np.random.default_rng(42)

n_simulations = 100_000

samples = rng.binomial(
    n=1,
    p=p,
    size=n_simulations
)

# 3. Calculate empirical probabilities
failure_probability = np.mean(samples == 1)
success_probability = np.mean(samples == 0)

print("Theoretical failure probability:", p)
print("Empirical failure probability:", failure_probability)

print("Theoretical success probability:", 1 - p)
print("Empirical success probability:", success_probability)

# 4. Calculate theoretical and empirical mean
theoretical_mean = p
empirical_mean = np.mean(samples)

print("\nTheoretical mean:", theoretical_mean)
print("Empirical mean:", empirical_mean)

# 5. Calculate theoretical and empirical variance
theoretical_variance = p * (1 - p)
empirical_variance = np.var(samples)

print("\nTheoretical variance:", theoretical_variance)
print("Empirical variance:", empirical_variance)

# 6. Visualize theoretical probability distribution
values = [0, 1]
probabilities = [1 - p, p]

plt.bar(values, probabilities, width=0.5)

plt.xticks([0, 1], ["No Failure (0)", "Failure (1)"])
plt.xlabel("Outcome")
plt.ylabel("Probability")
plt.title("Bernoulli Distribution")

plt.ylim(0, 1)
plt.grid(axis="y", alpha=0.3)
plt.show()
