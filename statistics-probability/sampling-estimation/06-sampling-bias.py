import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Random generator
rng = np.random.default_rng(42)

# 2. Create population
population_size = 10_000

population = pd.DataFrame({
    "Module_ID": range(1, population_size + 1),
    "Complexity": rng.integers(1, 31, population_size)
})

# 3. Create complexity groups
population["Complexity_Level"] = pd.cut(
    population["Complexity"],
    bins=[0, 10, 20, 30],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)

# 4. Generate defect probability based on complexity
defect_probability = (
    population["Complexity"] / 30 * 0.6
)

population["Defects"] = rng.binomial(
    n=1,
    p=defect_probability
)

# 5. Create a random sample
random_sample = population.sample(
    n=1000,
    replace=False,
    random_state=42
)

# 6. Create a biased sample
high_complexity = population[
    population["Complexity_Level"] == "High"
]

low_medium_complexity = population[
    population["Complexity_Level"] != "High"
]

biased_sample = pd.concat([
    high_complexity.sample(
        n=500,
        random_state=42
    ),
    low_medium_complexity.sample(
        n=500,
        random_state=42
    )
])

# 7. Compare defect rates
results = pd.DataFrame({
    "Dataset": [
        "Population",
        "Random Sample",
        "Biased Sample"
    ],
    "Defect Rate": [
        population["Defects"].mean(),
        random_sample["Defects"].mean(),
        biased_sample["Defects"].mean()
    ]
})

print(results)

# 8. Visualize results
plt.figure(figsize=(9, 5))

sns.barplot(
    data=results,
    x="Dataset",
    y="Defect Rate"
)

plt.title("Comparison of Defect Rates")
plt.ylabel("Defect Rate")
plt.xlabel("Dataset")
plt.tight_layout()
plt.show()