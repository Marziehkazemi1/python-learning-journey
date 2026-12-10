import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Possible number of bugs
x_values = np.array([0, 1, 2, 3])

# PMF
probabilities = np.array([0.4, 0.3, 0.2, 0.1])

# Calculate CDF
cdf = np.cumsum(probabilities)

df = pd.DataFrame({
    "Number_of_Bugs": x_values,
    "PMF": probabilities,
    "CDF": cdf
})

print(df)

# Probability of at most 2 bugs
print("P(X <= 2):", cdf[x_values == 2][0])




# Generate API response times
rng = np.random.default_rng(42)

samples = rng.uniform(
    low=0,
    high=10,
    size=100_000
)

# Calculate empirical CDF at x = 5
cdf_at_5 = np.mean(samples <= 5)

print("Empirical F(5):", cdf_at_5)

# Theoretical CDF
theoretical_cdf = 5 / 10

print("Theoretical F(5):", theoretical_cdf)

# Calculate empirical probability between 2 and 5
probability = np.mean(
    (samples > 2) & (samples <= 5)
)

print("P(2 < X <= 5):", probability)



#chart
sorted_samples = np.sort(samples)

empirical_cdf = (
    np.arange(1, len(sorted_samples) + 1)
    / len(sorted_samples)
)

plt.figure(figsize=(9, 5))

plt.plot(
    sorted_samples,
    empirical_cdf,
    label="Empirical CDF"
)

plt.title("Cumulative Distribution Function")
plt.xlabel("API Response Time (ms)")
plt.ylabel("Cumulative Probability")

plt.xlim(0, 10)
plt.ylim(0, 1.05)

plt.grid(alpha=0.3)
plt.legend()
plt.show()
