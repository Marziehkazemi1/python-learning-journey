import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

rng = np.random.default_rng(42)

# Simulated model performance scores
model_a = rng.normal(0.80, 0.04, 30)
model_b = rng.normal(0.85, 0.04, 30)

# Observed difference
observed_diff = model_b.mean() - model_a.mean()

# Combine scores
combined = np.concatenate([model_a, model_b])

# Permutation test
n_permutations = 10_000
permuted_diffs = []

for _ in range(n_permutations):

    shuffled = rng.permutation(combined)

    group_a = shuffled[:len(model_a)]
    group_b = shuffled[len(model_a):]

    diff = group_b.mean() - group_a.mean()

    permuted_diffs.append(diff)

permuted_diffs = np.array(permuted_diffs)

# Two-sided p-value
p_value = (
    np.sum(np.abs(permuted_diffs) >= abs(observed_diff)) + 1
) / (n_permutations + 1)

alpha = 0.05

print("Model A mean:", model_a.mean())
print("Model B mean:", model_b.mean())
print("Observed difference:", observed_diff)
print("P-value:", p_value)

if p_value <= alpha:
    print("Reject H0")
else:
    print("Fail to reject H0")

# Visualization
plt.figure(figsize=(10, 5))

sns.histplot(
    permuted_diffs,
    bins=40,
    kde=True
)

plt.axvline(
    observed_diff,
    color="red",
    linestyle="--",
    label="Observed difference"
)

plt.axvline(
    -observed_diff,
    color="red",
    linestyle="--"
)

plt.title("Permutation Test Distribution")
plt.xlabel("Difference in Mean Performance")
plt.legend()
plt.tight_layout()
plt.show()