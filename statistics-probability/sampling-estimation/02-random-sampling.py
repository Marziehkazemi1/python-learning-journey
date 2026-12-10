import numpy as np
import pandas as pd

# ==========================================
# 1. Generate Population
# ==========================================

rng = np.random.default_rng(42)

population_size = 10_000

population = pd.DataFrame({
    "Module_ID": range(1, population_size + 1),
    "LOC": rng.integers(50, 1000, population_size),
    "Complexity": rng.integers(1, 30, population_size),
    "Defects": rng.binomial(1, 0.3, population_size)
})

print("Population:")
print(population.head())


# ==========================================
# 2. Random Sampling
# ==========================================

sample_size = 500

sample_indices = rng.choice(
    population.index,
    size=sample_size,
    replace=False
)

sample = population.loc[sample_indices].copy()

print("\nRandom Sample:")
print(sample.head())


# ==========================================
# 3. Compare Population and Sample
# ==========================================

print("\nPopulation Statistics")
print("---------------------")

print(population[["LOC", "Complexity", "Defects"]].mean())


print("\nSample Statistics")
print("-----------------")

print(sample[["LOC", "Complexity", "Defects"]].mean())


# ==========================================
# 4. Compare Sample Sizes
# ==========================================

sample_sizes = [100, 500, 1000, 3000]

results = []

for size in sample_sizes:

    indices = rng.choice(
        population.index,
        size=size,
        replace=False
    )

    current_sample = population.loc[indices]

    results.append({
        "Sample Size": size,
        "Mean LOC": current_sample["LOC"].mean(),
        "Mean Complexity": current_sample["Complexity"].mean(),
        "Defect Rate": current_sample["Defects"].mean()
    })


results_df = pd.DataFrame(results)

print("\nDifferent Sample Sizes")
print("----------------------")

print(results_df.round(3).to_string(index=False))
