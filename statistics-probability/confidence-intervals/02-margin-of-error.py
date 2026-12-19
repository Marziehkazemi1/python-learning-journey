import numpy as np

mean_f1 = 0.85
std = 0.10
n = 100

# Standard Error
se = std / np.sqrt(n)

# 95% Confidence Level
z = 1.96

# Margin of Error
me = z * se

# Confidence Interval
lower = mean_f1 - me
upper = mean_f1 + me

print("Mean F1:", mean_f1)
print("Standard Error:", se)
print("Margin of Error:", me)
print("Confidence Interval:", lower, upper)