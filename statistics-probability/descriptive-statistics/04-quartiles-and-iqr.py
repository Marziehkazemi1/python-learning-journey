import numpy as np
import pandas as pd

data = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])

q1 = np.quantile(data, 0.25)
q2 = np.quantile(data, 0.50)
q3 = np.quantile(data, 0.75)

iqr = q3 - q1

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)
print("IQR:", iqr)


#pandas
df = pd.DataFrame({
    "execution_time": [10, 20, 30, 40, 50, 60, 70, 80, 90]
})

q1 = df["execution_time"].quantile(0.25)
q2 = df["execution_time"].quantile(0.50)
q3 = df["execution_time"].quantile(0.75)

iqr = q3 - q1

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)
print("IQR:", iqr)