import numpy as np
import pandas as pd

# ==========================================
# 1. Generate Population
# ==========================================

rng = np.random.default_rng(42)

population_size = 100_000

population = pd.DataFrame({
    "Module_ID": range(1, population_size + 1),

    "Response_Time": rng.normal(
        loc=200,
        scale=40,
        size=population_size
    ),

    "Defect": rng.binomial(
        n=1,
        p=0.2,
        size=population_size
    )
})

# ==========================================
# 2. Calculate Population Parameters
# ==========================================

true_mean = population["Response_Time"].mean()

true_defect_rate = population["Defect"].mean()

print("True Population Mean:", true_mean)
print("True Defect Rate:", true_defect_rate)

# ==========================================
# 3. Draw a Random Sample
# ==========================================

sample_size = 500

sample = population.sample(
    n=sample_size,
    replace=False,
    random_state=42
)

# ==========================================
# 4. Point Estimation
# ==========================================

estimated_mean = sample["Response_Time"].mean()

estimated_defect_rate = sample["Defect"].mean()

print("\nPoint Estimation Results")

print("Estimated Mean:", estimated_mean)

print("Estimated Defect Rate:", estimated_defect_rate)

# ==========================================
# 5. Compare Population and Sample
# ==========================================

comparison = pd.DataFrame({
    "Parameter": [
        "Mean Response Time",
        "Defect Rate"
    ],

    "True Value": [
        true_mean,
        true_defect_rate
    ],

    "Estimated Value": [
        estimated_mean,
        estimated_defect_rate
    ]
})

comparison["Absolute Error"] = abs(
    comparison["True Value"] -
    comparison["Estimated Value"]
)

print("\n", comparison)
