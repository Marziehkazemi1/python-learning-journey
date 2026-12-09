import numpy as np
import matplotlib.pyplot as plt

# 1. Define uniform distribution parameters
a = 0
b = 10

# 2. Define the target interval
lower = 2
upper = 5

# 3. Generate random samples
rng = np.random.default_rng(42)

n_simulations = 100_000

samples = rng.uniform(
    low=a,
    high=b,
    size=n_simulations
)

# 4. Calculate theoretical probability
theoretical_probability = (upper - lower) / (b - a)

# 5. Calculate empirical probability
empirical_probability = np.mean(
    (samples >= lower) & (samples <= upper)
)

print("Theoretical probability:", theoretical_probability)
print("Empirical probability:", empirical_probability)

# 6. Calculate theoretical mean and variance
theoretical_mean = (a + b) / 2
theoretical_variance = ((b - a) ** 2) / 12

# 7. Calculate empirical mean and variance
empirical_mean = np.mean(samples)
empirical_variance = np.var(samples)

print("\nTheoretical mean:", theoretical_mean)
print("Empirical mean:", empirical_mean)

print("\nTheoretical variance:", theoretical_variance)
print("Empirical variance:", empirical_variance)

# 8. Visualize uniform distribution
x = np.linspace(a - 2, b + 2, 500)

pdf = np.where(
    (x >= a) & (x <= b),
    1 / (b - a),
    0
)

plt.plot(x, pdf, label="Uniform PDF")
plt.fill_between(
    x,
    pdf,
    where=(x >= lower) & (x <= upper),
    alpha=0.3,
    label="Probability between 2 and 5"
)

plt.xlabel("X")
plt.ylabel("Probability Density")
plt.title("Continuous Uniform Distribution")

plt.legend()
plt.grid(alpha=0.3)
plt.show()
