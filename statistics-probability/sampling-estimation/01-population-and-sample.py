import numpy as np

# 1. Random generator
rng = np.random.default_rng(42)

# 2. Generate population
population_size = 100_000

population = rng.normal(
    loc=200,
    scale=30,
    size=population_size
)

# 3. Select a sample
sample_size = 1_000

sample = rng.choice(
    population,
    size=sample_size,
    replace=False
)

# 4. Calculate population parameters
population_mean = np.mean(population)
population_std = np.std(population)

# 5. Calculate sample statistics
sample_mean = np.mean(sample)
sample_std = np.std(sample)

# 6. Display results
print("Population Statistics")
print("---------------------")
print(f"Population Size: {len(population)}")
print(f"Population Mean: {population_mean:.3f}")
print(f"Population Std: {population_std:.3f}")

print("\nSample Statistics")
print("-----------------")
print(f"Sample Size: {len(sample)}")
print(f"Sample Mean: {sample_mean:.3f}")
print(f"Sample Std: {sample_std:.3f}")

print("\nDifference")
print("----------")
print(f"Mean Difference: {abs(population_mean - sample_mean):.3f}")
print(f"Std Difference: {abs(population_std - sample_std):.3f}")
