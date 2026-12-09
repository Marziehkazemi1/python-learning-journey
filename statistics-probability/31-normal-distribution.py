import numpy as np
import matplotlib.pyplot as plt

# 1. Parameters of Normal Distribution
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

# 3. Calculate empirical statistics
sample_mean = np.mean(samples)
sample_variance = np.var(samples)
sample_std = np.std(samples)

print("Theoretical Mean:", mu)
print("Empirical Mean:", sample_mean)

print("Theoretical Variance:", sigma**2)
print("Empirical Variance:", sample_variance)

print("Theoretical Standard Deviation:", sigma)
print("Empirical Standard Deviation:", sample_std)

# 4. Calculate empirical probabilities
within_1_std = np.mean(
    (samples >= mu - sigma) &
    (samples <= mu + sigma)
)

within_2_std = np.mean(
    (samples >= mu - 2*sigma) &
    (samples <= mu + 2*sigma)
)

within_3_std = np.mean(
    (samples >= mu - 3*sigma) &
    (samples <= mu + 3*sigma)
)

print("Within 1 STD:", within_1_std)
print("Within 2 STD:", within_2_std)
print("Within 3 STD:", within_3_std)

# 5. Calculate theoretical PDF
x = np.linspace(
    mu - 4*sigma,
    mu + 4*sigma,
    1000
)

pdf = (
    1 / (sigma * np.sqrt(2 * np.pi))
) * np.exp(
    -((x - mu)**2) / (2 * sigma**2)
)

# 6. Plot histogram and theoretical PDF
plt.figure(figsize=(10, 6))

plt.hist(
    samples,
    bins=50,
    density=True,
    alpha=0.6,
    label="Simulated Data"
)

plt.plot(
    x,
    pdf,
    linewidth=2,
    label="Theoretical Normal PDF"
)

plt.axvline(
    mu,
    linestyle="--",
    label="Mean"
)

plt.title("Normal Distribution")
plt.xlabel("API Response Time (ms)")
plt.ylabel("Probability Density")
plt.legend()
plt.grid(alpha=0.3)

plt.show()
