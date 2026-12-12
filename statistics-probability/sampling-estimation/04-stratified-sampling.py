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

# 3. Define complexity strata
population["Complexity_Level"] = pd.cut(
    population["Complexity"],
    bins=[0, 10, 20, 30],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)

# 4. Define total sample size
sample_size = 1000

# 5. Calculate proportional allocation
strata_counts = population["Complexity_Level"].value_counts(
    sort=False
)

strata_sample_sizes = (
    strata_counts / len(population) * sample_size
).round().astype(int)

# 6. Select random samples from each stratum
samples = []

for stratum, current_sample_size in strata_sample_sizes.items():

    stratum_data = population[
        population["Complexity_Level"] == stratum
    ]

    selected_sample = stratum_data.sample(
        n=current_sample_size,
        replace=False,
        random_state=42
    )

    samples.append(selected_sample)

# 7. Combine all samples
stratified_sample = pd.concat(
    samples,
    ignore_index=True
)

# 8. Compare population and sample distributions
print("Population distribution:")
print(population["Complexity_Level"].value_counts(normalize=True))

print("\nSample distribution:")
print(stratified_sample["Complexity_Level"].value_counts(normalize=True))

print("\nPopulation means:")
print(population[["LOC", "Complexity", "Defects"]].mean())

print("\nStratified sample means:")
print(stratified_sample[["LOC", "Complexity", "Defects"]].mean())