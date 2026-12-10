import numpy as np
import matplotlib.pyplot as plt

# 1. Set the event rate
lam = 2

# 2. Generate random samples
rng = np.random.default_rng(42)

n_samples = 100_000

samples = rng.exponential(
    scale=1 / lam,
    size=n_samples
)

# 3. Calculate empirical statistics
sample_mean = np.mean(samples)
sample_variance = np.var(samples)
sample_std = np.std(samples)

# Theoretical statistics
theoretical_mean = 1 / lam
theoretical_variance = 1 / (lam ** 2)
theoretical_std = 1 / lam

print("Theoretical Mean:", theoretical_mean)
print("Empirical Mean:", sample_mean)

print("Theoretical Variance:", theoretical_variance)
print("Empirical Variance:", sample_variance)

print("Theoretical Standard Deviation:", theoretical_std)
print("Empirical Standard Deviation:", sample_std)

# 4. Calculate empirical and theoretical probabilities
time_limit = 0.5

empirical_probability = np.mean(samples <= time_limit)

theoretical_probability = (
    1 - np.exp(-lam * time_limit)
)

print("\nP(X <= 0.5)")
print("Empirical Probability:", empirical_probability)
print("Theoretical Probability:", theoretical_probability)

# 5. Calculate theoretical PDF
x = np.linspace(0, 4, 1000)

pdf = lam * np.exp(-lam * x)

# 6. Calculate theoretical CDF
cdf = 1 - np.exp(-lam * x)

# 7. Plot PDF
plt.figure(figsize=(10, 5))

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
    label="Theoretical PDF"
)

plt.title("Exponential Distribution - PDF")
plt.xlabel("Waiting Time (minutes)")
plt.ylabel("Probability Density")
plt.legend()
plt.grid(alpha=0.3)

plt.show()

# 8. Plot CDF
plt.figure(figsize=(10, 5))

plt.plot(
    x,
    cdf,
    linewidth=2,
    label="Theoretical CDF"
)

plt.title("Exponential Distribution - CDF")
plt.xlabel("Waiting Time (minutes)")
plt.ylabel("Cumulative Probability")
plt.legend()
plt.grid(alpha=0.3)

plt.show()
