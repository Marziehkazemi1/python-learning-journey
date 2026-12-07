import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=42)
# One random experiment
outcome = rng.choice(["Head", "Tail"])
print("Outcome:", outcome)




rng = np.random.default_rng(seed=42)

results = rng.choice(
    ["Pass", "Fail"],
    size=1000,
    p=[0.8, 0.2]
)

success_count = np.sum(results == "Pass")
failure_count = np.sum(results == "Fail")

print("Total Trials:", len(results))
print("Success:", success_count)
print("Failure:", failure_count)
print("Empirical Failure Rate:", failure_count / len(results))




results = pd.Series([
    "Pass", "Pass", "Fail", "Pass",
    "Fail", "Pass", "Pass", "Pass",
    "Fail", "Pass"
])

counts = results.value_counts()

probabilities = results.value_counts(normalize=True)

print("Counts:")
print(counts)
print("\nProbabilities:")
print(probabilities)