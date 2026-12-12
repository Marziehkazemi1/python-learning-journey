import numpy as np
import pandas as pd

# 1. Random generator
rng = np.random.default_rng(42)

# 2. Create population
population_size = 10_000

population = pd.DataFrame({
    "Module_ID": range(1, population_size + 1),
    "LOC": rng.integers(50, 1000, population_size),
    "Complexity": rng.integers(1, 30, population_size),
    "Defects": rng.binomial(1, 0.3, population_size)
})

# 3. Define sample size
sample_size = 1000

# 4. Calculate sampling interval
k = population_size // sample_size

# 5. Select random starting point
start = rng.integers(0, k)

# 6. Generate systematic indices
sample_indices = np.arange(
    start,
    population_size,
    k
)

# 7. Select sample
systematic_sample = population.iloc[
    sample_indices
].copy()

# 8. Display results
print("Population size:", len(population))
print("Sampling interval:", k)
print("Starting index:", start)
print("Sample size:", len(systematic_sample))

print("\nFirst selected modules:")
print(systematic_sample.head(10))

print("\nPopulation means:")
print(population[["LOC", "Complexity", "Defects"]].mean())

print("\nSystematic sample means:")
print(systematic_sample[["LOC", "Complexity", "Defects"]].mean())