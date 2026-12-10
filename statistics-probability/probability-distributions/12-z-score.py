import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Sample software test execution times
execution_times = np.array([
    100, 110, 95, 105, 120,
    90, 115, 100, 140, 60,
    130, 105, 98, 102, 125
])

# 2. Calculate mean and standard deviation
mean = np.mean(execution_times)
std = np.std(execution_times)

print("Mean:", mean)
print("Standard Deviation:", std)

# 3. Calculate Z-scores
z_scores = (execution_times - mean) / std

# 4. Create a DataFrame
df = pd.DataFrame({
    "Execution Time": execution_times,
    "Z-score": z_scores
})

print("\nZ-score Analysis:")
print(df.round(3))

# 5. Identify unusual observations
threshold = 2

df["Unusual"] = np.abs(df["Z-score"]) > threshold

print("\nUnusual Observations:")
print(df[df["Unusual"]])

# 6. Plot execution times and their mean
plt.figure(figsize=(10, 5))

plt.hist(
    execution_times,
    bins=8,
    alpha=0.7,
    edgecolor="black"
)

plt.axvline(
    mean,
    linestyle="--",
    label="Mean"
)

plt.title("Software Test Execution Times")
plt.xlabel("Execution Time (ms)")
plt.ylabel("Frequency")
plt.legend()
plt.grid(alpha=0.3)

plt.show()

# 7. Plot Z-scores
plt.figure(figsize=(10, 5))

plt.bar(
    np.arange(len(z_scores)),
    z_scores
)

plt.axhline(0, linestyle="-")
plt.axhline(2, linestyle="--", label="+2")
plt.axhline(-2, linestyle="--", label="-2")

plt.title("Z-score of Test Execution Times")
plt.xlabel("Test Index")
plt.ylabel("Z-score")
plt.legend()
plt.grid(alpha=0.3)

plt.show()
