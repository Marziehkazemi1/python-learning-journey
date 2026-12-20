import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Software Module Data
# ==========================================

total_modules = 100
buggy_modules = 20

# ==========================================
# 2. Calculate Proportion
# ==========================================

p_hat = buggy_modules / total_modules

print("Buggy Module Proportion:", p_hat)

# ==========================================
# 3. Calculate Standard Error
# ==========================================

standard_error = np.sqrt(
    p_hat * (1 - p_hat) / total_modules
)

# ==========================================
# 4. Calculate 95% Confidence Interval
# ==========================================

z = 1.96

margin_of_error = z * standard_error

lower_bound = p_hat - margin_of_error
upper_bound = p_hat + margin_of_error

print("Standard Error:", standard_error)
print("Margin of Error:", margin_of_error)

print("95% Confidence Interval:")
print(lower_bound, upper_bound)

# ==========================================
# 5. Visualize
# ==========================================

plt.figure(figsize=(8, 4))

plt.errorbar(
    x=p_hat,
    y=1,
    xerr=margin_of_error,
    fmt="o",
    capsize=10
)

plt.axvline(
    p_hat,
    color="red",
    linestyle="--",
    label="Observed Proportion"
)

plt.xlim(0, 1)
plt.xlabel("Bug Proportion")
plt.yticks([])
plt.title("95% Confidence Interval for Bug Proportion")
plt.legend()
plt.grid(alpha=0.3)

plt.show()
