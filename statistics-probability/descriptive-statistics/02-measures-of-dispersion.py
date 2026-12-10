import numpy as np
import pandas as pd
import math

project_a = [90, 95, 100, 105, 110]
project_b = [10, 50, 100, 150, 190]

#range
data = project_a
data_range = max(data) - min(data)
print("Range:", data_range)

#Population Variance
data = project_a
mean = sum(data) / len(data)
squared_deviations = [
    (x - mean) ** 2
    for x in data
]
population_variance = (
    sum(squared_deviations) / len(data)
)
print("Population Variance:", population_variance)

#sample variance
sample_variance = (
    sum(squared_deviations) / (len(data) - 1)
)
print("Sample Variance:", sample_variance)

#Standard Deviation
population_std = math.sqrt(population_variance)
sample_std = math.sqrt(sample_variance)
print("Population SD:", population_std)
print("Sample SD:", sample_std)

#Coefficient of Variation
cv = (population_std / mean) * 100
print("CV:", cv)


#numpy
data = np.array([90, 95, 100, 105, 110])

# Range
data_range = np.ptp(data)

# Population Variance
population_variance = np.var(data, ddof=0)

# Sample Variance
sample_variance = np.var(data, ddof=1)

# Population Standard Deviation
population_std = np.std(data, ddof=0)

# Sample Standard Deviation
sample_std = np.std(data, ddof=1)

print("Range:", data_range)
print("Population Variance:", population_variance)
print("Sample Variance:", sample_variance)
print("Population SD:", population_std)
print("Sample SD:", sample_std)


#pandas
df = pd.DataFrame({
    "Project_A": [90, 95, 100, 105, 110],
    "Project_B": [10, 50, 100, 150, 190]
})

data_range = df.max() - df.min()
print(data_range)

sample_variance = df.var()
population_variance = df.var(ddof=0)
print("Sample Variance:")
print(sample_variance)
print("Population Variance:")
print(population_variance)

sample_std = df.std()
population_std = df.std(ddof=0)
print("Sample SD:")
print(sample_std)
print("Population SD:")
print(population_std)

cv = (
    df.std(ddof=0) /
    df.mean()
) * 100
print("CV:")
print(cv)

summary = pd.DataFrame({
    "Mean": df.mean(),
    "Range": df.max() - df.min(),
    "Variance": df.var(ddof=0),
    "Std": df.std(ddof=0),
    "CV": (df.std(ddof=0) / df.mean()) * 100
})
print(summary)