import numpy as np
import pandas as pd

# 1. Create a random generator
rng = np.random.default_rng(42)

# 2. Create a population
population_size = 1000

population = pd.DataFrame({
    "Module_ID": range(1, population_size + 1),
    "LOC": rng.integers(50, 1000, population_size),
    "Complexity": rng.integers(1, 30, population_size),
    "Defects": rng.binomial(1, 0.3, population_size)
})

# 3. Define sample size
sample_size = 100

# 4. Simple Random Sampling Without Replacement
sample_indices = rng.choice(
    population.index,
    size=sample_size,
    replace=False
)

sample_without_replacement = population.loc[
    sample_indices
].copy()

# 5. Simple Random Sampling With Replacement
sample_indices_with_replacement = rng.choice(
    population.index,
    size=sample_size,
    replace=True
)

sample_with_replacement = population.loc[
    sample_indices_with_replacement
].copy()

# 6. Check results
print("Population size:", len(population))

print(
    "Sample size without replacement:",
    len(sample_without_replacement)
)

print(
    "Unique modules without replacement:",
    sample_without_replacement["Module_ID"].nunique()
)

print(
    "Sample size with replacement:",
    len(sample_with_replacement)
)

print(
    "Unique modules with replacement:",
    sample_with_replacement["Module_ID"].nunique()
)

# 7. Compare statistics
print("\nPopulation statistics:")
print(population[["LOC", "Complexity", "Defects"]].mean())

print("\nSample statistics:")
print(
    sample_without_replacement[
        ["LOC", "Complexity", "Defects"]
    ].mean()
)