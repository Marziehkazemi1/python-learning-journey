
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. Generate Population
# ==========================================

rng = np.random.default_rng(42)

population_size = 100_000

mu = 200
sigma = 40

population = rng.normal(
    loc=mu,
    scale=sigma,
    size=population_size
)

# ==========================================
# 2. Calculate Standard Error
# ==========================================

sample_sizes = [25, 100, 400, 900, 1600]

results = []

for n in sample_sizes:

    sample = rng.choice(
        population,
        size=n,
        replace=False
    )

    sample_mean = np.mean(sample)
    sample_std = np.std(sample, ddof=1)

    estimated_se = sample_std / np.sqrt(n)

    theoretical_se = sigma / np.sqrt(n)

    results.append({
        "Sample Size": n,
        "Sample Mean": sample_mean,
        "Sample SD": sample_std,
        "Estimated SE": estimated_se,
        "Theoretical SE": theoretical_se
    })

results_df = pd.DataFrame(results)

print(results_df.round(3))

# ==========================================
# 3. Visualize Standard Error
# ==========================================

plt.figure(figsize=(9, 5))

plt.plot(
    results_df["Sample Size"],
    results_df["Estimated SE"],
    marker="o",
    label="Estimated SE"
)

plt.plot(
    results_df["Sample Size"],
    results_df["Theoretical SE"],
    marker="s",
    linestyle="--",
    label="Theoretical SE"
)

plt.xlabel("Sample Size")
plt.ylabel("Standard Error (ms)")
plt.title("Sample Size vs Standard Error")

plt.legend()
plt.grid(alpha=0.3)
plt.show()
