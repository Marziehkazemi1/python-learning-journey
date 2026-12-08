import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

# Generate API response times
samples = rng.uniform(
    low=0,
    high=10,
    size=100_000
)

# Calculate probability between 2 and 5
probability = np.mean(
    (samples >= 2) & (samples <= 5)
)

print("Empirical Probability:", probability)

# Theoretical probability
theoretical_probability = (5 - 2) / 10

print("Theoretical Probability:", theoretical_probability)

# Plot PDF
x = np.linspace(0, 10, 500)
pdf = np.full_like(x, 0.1)

plt.figure(figsize=(9, 5))

plt.plot(x, pdf, label="PDF")

# Shade the area between 2 and 5
plt.fill_between(
    x,
    pdf,
    where=(x >= 2) & (x <= 5),
    alpha=0.4,
    label="Probability = 0.3"
)

plt.title("Probability Density Function")
plt.xlabel("API Response Time (ms)")
plt.ylabel("Density")

plt.legend()
plt.grid(alpha=0.3)
plt.show()
