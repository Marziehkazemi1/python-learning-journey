import numpy as np

# F1 scores of CNN
cnn = np.array([
    0.70, 0.72, 0.75, 0.74, 0.78,
    0.73, 0.76, 0.71, 0.77, 0.74
])

# F1 scores of Hybrid model
hybrid = np.array([
    0.80, 0.82, 0.85, 0.84, 0.88,
    0.83, 0.86, 0.81, 0.87, 0.84
])

# Calculate means
mean_cnn = cnn.mean()
mean_hybrid = hybrid.mean()

# Calculate standard deviations
std_cnn = cnn.std(ddof=1)
std_hybrid = hybrid.std(ddof=1)

# Calculate pooled standard deviation
n1 = len(cnn)
n2 = len(hybrid)

pooled_std = np.sqrt(
    (
        (n1 - 1) * std_cnn**2 +
        (n2 - 1) * std_hybrid**2
    ) / (n1 + n2 - 2)
)

# Calculate Cohen's d
cohens_d = (mean_hybrid - mean_cnn) / pooled_std

print("CNN Mean:", mean_cnn)
print("Hybrid Mean:", mean_hybrid)
print("Pooled Standard Deviation:", pooled_std)
print("Cohen's d:", cohens_d)
