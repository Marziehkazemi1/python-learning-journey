import numpy as np

rng = np.random.default_rng(42)

# ==========================================
# 1. Create Sample Data
# ==========================================

model_a = rng.normal(0.80, 0.04, 30)
model_b = rng.normal(0.85, 0.04, 30)

# ==========================================
# 2. Observed Difference
# ==========================================

observed_diff = model_b.mean() - model_a.mean()

print("Mean A:", model_a.mean())
print("Mean B:", model_b.mean())
print("Observed Difference:", observed_diff)

# ==========================================
# 3. Permutation Test
# ==========================================

combined = np.concatenate([model_a, model_b])

n_a = len(model_a)
n_permutations = 10000

permuted_diffs = []

for _ in range(n_permutations):

    shuffled = rng.permutation(combined)

    shuffled_a = shuffled[:n_a]
    shuffled_b = shuffled[n_a:]

    diff = shuffled_b.mean() - shuffled_a.mean()

    permuted_diffs.append(diff)

permuted_diffs = np.array(permuted_diffs)

# ==========================================
# 4. Calculate P-value
# ==========================================

extreme_count = np.sum(
    np.abs(permuted_diffs) >= np.abs(observed_diff)
)

p_value = (extreme_count + 1) / (n_permutations + 1)

alpha = 0.05

print("P-value:", p_value)

if p_value <= alpha:
    print("Reject H0: Significant difference")
else:
    print("Fail to reject H0: Not enough evidence")
