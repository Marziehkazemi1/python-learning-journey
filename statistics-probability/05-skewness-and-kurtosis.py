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