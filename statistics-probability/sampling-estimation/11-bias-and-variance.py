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
# 2. Define Estimators
# ==========================================

def estimator_a(sample):
    return np.mean(sample)


def estimator_b(sample):
    return np.mean(sample[:len(sample) // 2])


def estimator_c(sample):
    return np.mean(sample) + 10

# ==========================================
# 3. Repeated Sampling
# ==========================================

sample_size = 500
n_simulations = 1000

results = {
    "Estimator A": [],
    "Estimator B": [],
    "Estimator C": []
}

for _ in range(n_simulations):

    sample = rng.choice(
        population,
        size=sample_size,
        replace=False
    )

    results["Estimator A"].append(
        estimator_a(sample)
    )

    results["Estimator B"].append(
        estimator_b(sample)
    )

    results["Estimator C"].append(
        estimator_c(sample)
    )

results_df = pd.DataFrame(results)

# ==========================================
# 4. Calculate Bias, Variance and MSE
# ==========================================

summary = []

for name in results_df.columns:

    estimates = results_df[name]

    bias = estimates.mean() - true_mean

    variance = estimates.var(ddof=1)

    mse = np.mean(
        (estimates - true_mean) ** 2
    )

    summary.append({
        "Estimator": name,
        "Bias": bias,
        "Variance": variance,
        "MSE": mse
    })

summary_df = pd.DataFrame(summary)

print("True Population Mean:", true_mean)

print("\nEstimator Evaluation:")
print(summary_df.round(3))
