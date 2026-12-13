import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Original Sample
# ==========================================

rng = np.random.default_rng(42)

original_sample = rng.normal(
    loc=200,
    scale=40,
    size=100
)

sample_mean = original_sample.mean()

print("Original Sample Mean:", sample_mean)

# ==========================================
# 2. Bootstrap Sampling
# ==========================================

n_bootstrap = 10_000
sample_size = len(original_sample)

bootstrap_means = []

for _ in range(n_bootstrap):

    bootstrap_sample = rng.choice(
        original_sample,
        size=sample_size,
        replace=True
    )

    bootstrap_mean = bootstrap_sample.mean()

    bootstrap_means.append(bootstrap_mean)

bootstrap_means = np.array(bootstrap_means)

# ==========================================
# 3. Bootstrap Statistics
# ==========================================

bootstrap_mean = bootstrap_means.mean()
bootstrap_se = bootstrap_means.std(ddof=1)

print("\nBootstrap Results")
print("Mean of Bootstrap Means:", bootstrap_mean)
print("Bootstrap Standard Error:", bootstrap_se)

# ==========================================
# 4. Bootstrap Confidence Interval
# ==========================================

lower_bound = np.percentile(
    bootstrap_means,
    2.5
)

upper_bound = np.percentile(
    bootstrap_means,
    97.5
)

print("\n95% Bootstrap Confidence Interval:")
print(f"[{lower_bound:.2f}, {upper_bound:.2f}]")

# ==========================================
# 5. Visualization
# ==========================================

sns.histplot(
    bootstrap_means,
    bins=50,
    kde=True
)

plt.axvline(
    sample_mean,
    color="red",
    linestyle="--",
    label="Original Sample Mean"
)

plt.axvline(
    lower_bound,
    color="green",
    linestyle=":",
    label="Lower Bound"
)

plt.axvline(
    upper_bound,
    color="green",
    linestyle=":",
    label="Upper Bound"
)

plt.title("Bootstrap Distribution of Sample Mean")
plt.xlabel("Bootstrap Mean (ms)")
plt.ylabel("Frequency")
plt.legend()
plt.show()
