import numpy as np
import pandas as pd
from scipy import stats

data = [10, 20, 30, 30, 40, 50]

#mean
mean = sum(data) / len(data)
print(mean)

#median
sorted_data = sorted(data)
n = len(sorted_data)
if n%2 == 1:
    median = sorted_data[n//2]
else:
    median = (
        sorted_data[n // 2-1] +
        sorted_data[n // 2]
    ) / 2
print(median)

#mode
frequencies = {}
for value in data:
    frequencies[value] = frequencies.get(value, 0) + 1

max_frequencies = max(frequencies.values())

modes = [
    value
    for value, frequencies in frequencies.items()
    if frequencies == max_frequencies
]
print(modes)


#with numpy
data = np.array([10,20,30,40,50])
# Mean
mean = np.mean(data)

# Median
median = np.median(data)

print("Mean:", mean)
print("Median:", median)

#Mode
data = [10, 20, 30, 30, 40, 50]
result = stats.mode(data)
print("Mode:", result.mode)
print("Frequency:", result.count)


#with pandas
df = pd.DataFrame({
    "LOC": [100, 120, 130, 140, 150, 160, 2000],
    "Complexity": [2, 3, 3, 4, 5, 5, 5],
    "Defects": [0, 1, 0, 2, 1, 3, 8]
})

mean_values = df.mean(numeric_only=True)
print(mean_values)

median_values = df.median(numeric_only=True)
print(median_values)

mode_values = df.mode(numeric_only=True)
print(mode_values)


summary = pd.DataFrame({
    "Mean": df.mean(numeric_only=True),
    "Median": df.median(numeric_only=True),
    "Mode": df.mode(numeric_only=True).iloc[0]
})
print(summary)