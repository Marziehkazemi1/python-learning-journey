import numpy as np

rng = np.random.default_rng(42)

f1_scores = np.array([
    0.90, 0.70, 0.75, 0.65,
    0.85, 0.78, 0.82, 0.73
])

mean_f1 = f1_scores.mean()
std_f1 = f1_scores.std(ddof=1)

print("Mean F1:", mean_f1)
print("Standard Deviation:", std_f1)