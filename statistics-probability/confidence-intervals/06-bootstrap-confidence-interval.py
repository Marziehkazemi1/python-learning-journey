import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Original Dataset
# ==========================================

rng = np.random.default_rng(42)

original_f1_scores = rng.normal(
    loc=0.82,
    scale=0.05,
    size=100
)

original_f1_scores = np.clip(
    original_f1_scores, 0, 1
)

original_mean = original_f1_scores.mean()

print("Original Mean F1:", original_mean)

# ==========================================
# 2. Bootstrap Sampling
# ==========================================

n_bootstrap = 1000
sample_size = len(original_f1_scores)

bootstrap_means = []

for _ in range(n_bootstrap):

    bootstrap_sample = rng.choice(
        original_f1_scores,
        size=sample_size,
        replace=True
    )

    bootstrap_mean = bootstrap_sample.mean()

    bootstrap_means.append(bootstrap_mean)

bootstrap_means = np.array(bootstrap_means)

# ==========================================
# 3. Confidence Interval
# ==========================================

lower_bound = np.percentile(
    bootstrap_means, 2.5
)

upper_bound = np.percentile(
    bootstrap_means, 97.5
)

print("Bootstrap 95% CI:")
print(lower_bound, upper_bound)

# ==========================================
# 4. Visualization
# ==========================================

sns.histplot(
    bootstrap_means,
    bins=30,
    kde=True
)

plt.axvline(
    original_mean,
    color="red",
    linestyle="--",
    label="Original Mean"
)

plt.axvline(
    lower_bound,
    color="green",
    linestyle="--",
    label="Lower CI"
)

plt.axvline(
    upper_bound,
    color="green",
    linestyle="--",
    label="Upper CI"
)

plt.title("Bootstrap Confidence Interval")
plt.xlabel("F1 Score")
plt.legend()
plt.show()
