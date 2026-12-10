import numpy as np
from scipy.stats import skew
import pandas as pd

data = np.array([10, 20, 30, 40, 50, 60, 200])
mean = np.mean(data)
std = np.std(data)
skewness = np.mean((data - mean) ** 3) / std ** 3
print("Skewness:", skewness)


data = [10, 20, 30, 40, 50, 60, 200]
print(skew(data, bias=True))
print(skew(data, bias=False))


df = pd.DataFrame({
    "execution_time": [10, 20, 30, 40, 50, 60, 200]
})
print(df["execution_time"].skew())



#kurtosis
data = np.array([10, 20, 30, 40, 50, 60, 200])
mean = np.mean(data)
std = np.std(data)
kurtosis = np.mean((data - mean) ** 4) / std ** 4
excess_kurtosis = kurtosis - 3
print("Kurtosis:", kurtosis)
print("Excess Kurtosis:", excess_kurtosis)


data = [10, 20, 30, 40, 50, 60, 200]
print("Fisher:", kurtosis(data, fisher=True, bias=False))
print("Pearson:", kurtosis(data, fisher=False, bias=False))

#pandas
df = pd.DataFrame({
    "execution_time": [10, 20, 30, 40, 50, 60, 200]
})
print(df["execution_time"].kurt())