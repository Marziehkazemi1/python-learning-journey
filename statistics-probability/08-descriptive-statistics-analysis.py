import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "LOC": [120, 150, 200, 180, 300, 450, 500, 220, 160, 900],
    "Cyclomatic_Complexity": [5, 7, 10, 8, 15, 20, 25, 11, 6, 45],
    "Operators": [30, 40, 55, 48, 70, 90, 100, 60, 35, 180],
    "Operands": [20, 25, 35, 30, 45, 60, 70, 40, 22, 130],
    "Execution_Time": [10, 12, 15, 14, 20, 25, 30, 18, 11, 150],
    "Defects": [0, 1, 2, 1, 3, 5, 6, 2, 1, 15]
}

df = pd.DataFrame(data)

print(df.head())
print(df.info())
print(df.describe())

print("Mean:")
print(df.mean())

print("\nMedian:")
print(df.median())

print("\nMode:")
print(df.mode().iloc[0])

print("Minimum:")
print(df.min())

print("\nMaximum:")
print(df.max())

print("\nRange:")
print(df.max() - df.min())

print("\nVariance:")
print(df.var())

print("\nStandard Deviation:")
print(df.std())

quantiles = df.quantile([0.25, 0.50, 0.75, 0.90])
print(quantiles)

q1 = df.quantile(0.25)
q3 = df.quantile(0.75)

iqr = q3 - q1

print("IQR:")
print(iqr)

print("Skewness:")
print(df.skew())

print("\nKurtosis:")
print(df.kurt())


q1 = df.quantile(0.25)
q3 = df.quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outlier_mask = (
    (df < lower_bound) |
    (df > upper_bound)
)

print(outlier_mask)

print("\nOutlier Values:")
for column in df.columns:
    print(column, df.loc[outlier_mask[column], column].tolist())