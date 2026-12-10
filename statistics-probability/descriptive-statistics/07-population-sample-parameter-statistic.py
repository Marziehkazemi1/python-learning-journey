import numpy as np
import pandas as pd

data = np.array([10, 20, 30, 40, 50])

# Population
population_mean = np.mean(data)
population_variance = np.var(data, ddof=0)
population_std = np.std(data, ddof=0)

# Sample
sample_mean = np.mean(data)
sample_variance = np.var(data, ddof=1)
sample_std = np.std(data, ddof=1)

print("Population Mean:", population_mean)
print("Population Variance:", population_variance)
print("Population Std:", population_std)

print("Sample Mean:", sample_mean)
print("Sample Variance:", sample_variance)
print("Sample Std:", sample_std)


#pandas
data = pd.Series([10, 20, 30, 40, 50])

print("Mean:", data.mean())

# Sample Variance
print("Sample Variance:", data.var())

# Population Variance
print("Population Variance:", data.var(ddof=0))

# Sample Standard Deviation
print("Sample Std:", data.std())

# Population Standard Deviation
print("Population Std:", data.std(ddof=0))