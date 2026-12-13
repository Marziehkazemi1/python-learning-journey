import numpy as np
import pandas as pd

# ==========================================
# 1. Generate Population
# ==========================================

rng = np.random.default_rng(42)

population_size = 100_000

population = rng.normal(
    loc=200,
    scale=40,
    size=population_size
)

true_mean = population.mean()

# ==========================================
# 2. Define Two Estimators
# ==========================================

def estimator_a(sample):
    return np.mean(sample)


def estimator_b(sample):
    first_half = sample[:len(sample) // 2]

    return np.mean(first_half)

# ==========================================
# 3. Repeated Sampling
# ==========================================

sample_size = 500
n_simulations = 1000

results = []

for simulation in range(n_simulations):

    sample = rng.choice(
        population,
        size=sample_size,
        replace=False
    )

    estimate_a = estimator_a(sample)
    estimate_b = estimator_b(sample)

    results.append({
        "Estimator A": estimate_a,
        "Estimator B": estimate_b
    })

results_df = pd.DataFrame(results)

# ==========================================
# 4. Compare Estimators
# ==========================================

summary = pd.DataFrame({
    "Estimator": ["A", "B"],

    "Mean of Estimates": [
        results_df["Estimator A"].mean(),
        results_df["Estimator B"].mean()
    ],

    "Variance of Estimates": [
        results_df["Estimator A"].var(),
        results_df["Estimator B"].var()
    ]
})

summary["Bias"] = (
    summary["Mean of Estimates"] - true_mean
)

print("True Population Mean:", true_mean)

print("\nEstimator Comparison:")
print(summary.round(3))