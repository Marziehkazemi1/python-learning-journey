import numpy as np
import math

# ==========================================
# 1. Create Sample Data
# ==========================================

rng = np.random.default_rng(42)

model_a = rng.normal(0.80, 0.04, 100)
model_b = rng.normal(0.85, 0.04, 100)

# ==========================================
# 2. Calculate Observed Difference
# ==========================================

mean_a = model_a.mean()
mean_b = model_b.mean()

observed_diff = mean_b - mean_a

print("Mean A:", mean_a)
print("Mean B:", mean_b)
print("Observed Difference:", observed_diff)

# ==========================================
# 3. Calculate Standard Error
# ==========================================

variance_a = model_a.var(ddof=1)
variance_b = model_b.var(ddof=1)

standard_error = np.sqrt(
    variance_a / len(model_a) +
    variance_b / len(model_b)
)

# ==========================================
# 4. Calculate Z Score
# ==========================================

z_score = observed_diff / standard_error

# ==========================================
# 5. Calculate P-values
# ==========================================

# Two-tailed test
p_two_tailed = math.erfc(
    abs(z_score) / np.sqrt(2)
)

# Right-tailed test: B > A
p_right_tailed = 0.5 * math.erfc(
    z_score / np.sqrt(2)
)

# Left-tailed test: B < A
p_left_tailed = 0.5 * math.erfc(
    -z_score / np.sqrt(2)
)

# ==========================================
# 6. Print Results
# ==========================================

alpha = 0.05

print("\nZ Score:", z_score)

print("Two-tailed P-value:", p_two_tailed)
print("Right-tailed P-value:", p_right_tailed)
print("Left-tailed P-value:", p_left_tailed)

print("\nTwo-tailed significant:",
      p_two_tailed <= alpha)

print("Right-tailed significant:",
      p_right_tailed <= alpha)

print("Left-tailed significant:",
      p_left_tailed <= alpha)
