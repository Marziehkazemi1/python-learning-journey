import numpy as np
import pandas as pd
import math

data = [80, 20, 50, 10, 90, 40, 70, 30, 100, 60]
sorted_data = sorted(data)
print("Sorted Data:", sorted_data)

def calculate_nearest_rank(data, p):
    sorted_data = sorted(data)
    n = len(sorted_data)

    if not 0 <= p <= 1:
        raise ValueError("p must be between 0 and 1")

    if n == 0:
        raise ValueError("Data cannot be empty")

    if p == 0:
        return sorted_data[0]

    rank = math.ceil(p * n)
    return sorted_data[rank - 1]
data = [80, 20, 50, 10, 90, 40, 70, 30, 100, 60]
q80 = calculate_nearest_rank(data, 0.80)
print("80th Percentile:", q80)


def calculate_linear_quantile(data, p):
    sorted_data = sorted(data)
    n = len(sorted_data)
    if not 0 <= p <= 1:
        raise ValueError("p must be between 0 and 1")
    if n == 0:
        raise ValueError("Data cannot be empty")
    h = (n - 1) * p

    lower_index = math.floor(h)
    upper_index = math.ceil(h)

    fraction = h - lower_index

    lower_value = sorted_data[lower_index]
    upper_value = sorted_data[upper_index]

    quantile = (
        lower_value +
        fraction * (upper_value - lower_value)
    )
    return quantile

q80 = calculate_linear_quantile(data, 0.80)
print("80th Percentile:", q80)


#numpy
data = np.array([80, 20, 50, 10, 90, 40, 70, 30, 100, 60])

# Quantile
q80 = np.quantile(data, 0.80)

# Percentile
p80 = np.percentile(data, 80)

print("Quantile 0.80:", q80)
print("Percentile 80:", p80)


#Pandas
df = pd.DataFrame({
    "LOC": [100, 120, 150, 200, 250, 300, 400, 500, 700, 1000],
    "Complexity": [2, 3, 3, 4, 5, 5, 7, 8, 10, 15],
    "Defects": [0, 0, 1, 1, 2, 2, 3, 4, 6, 10]
})

loc_q80 = df["LOC"].quantile(0.80)
print(loc_q80)

quantiles = df["LOC"].quantile(
    [0.10, 0.25, 0.50, 0.75, 0.90]
)
print(quantiles)

quantiles = df.quantile(
    [0.10, 0.25, 0.50, 0.75, 0.90],
    numeric_only=True
)
print(quantiles)