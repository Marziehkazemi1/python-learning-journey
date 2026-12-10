import numpy as np
import matplotlib.pyplot as plt

# 1. Original Normal Distribution Parameters
mu = 200
sigma = 30

# 2. Generate random samples
rng = np.random.default_rng(42)

n_samples = 100_000

samples = rng.normal(
    loc=mu,
    scale=sigma,
    size=n_samples
)

# 3. Standardize the samples
z_scores = (samples - mu) / sigma

# 4. Calculate statistics before and after standardization
print("Original Data:")
print("Mean:", np.mean(samples))
print("Std:", np.std(samples))

print("\nStandardized Data:")
print("Mean:", np.mean(z_scores))
print("Std:", np.std(z_scores))

# 5. Standardize a specific observation
observation = 260

z_value = (observation - mu) / sigma

print("\nObservation:", observation)
print("Z-score:", z_value)

# 6. Plot standardized distribution
plt.figure(figsize=(10, 6))

plt.hist(
    z_scores,
    bins=50,
    density=True,
    alpha=0.6,
    label="Standardized Data"
)

# Theoretical Standard Normal PDF
z = np.linspace(-4, 4, 1000)

pdf = (
    1 / np.sqrt(2 * np.pi)
) * np.exp(
    -(z**2) / 2
)

plt.plot(
    z,
    pdf,
    linewidth=2,
    label="Standard Normal PDF"
)

plt.axvline(
    0,
    linestyle="--",
    label="Mean = 0"
)

plt.title("Standard Normal Distribution")
plt.xlabel("Z-score")
plt.ylabel("Probability Density")
plt.legend()
plt.grid(alpha=0.3)

plt.show()
