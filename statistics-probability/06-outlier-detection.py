import numpy as np
import pandas as pd

execution_times = np.array([
    100, 110, 105, 115, 108, 112, 120, 900
])

q1 = np.percentile(execution_times, 25)
q3 = np.percentile(execution_times, 75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = execution_times[
    (execution_times < lower_bound) |
    (execution_times > upper_bound)
]

print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)
print("Outliers:", outliers)