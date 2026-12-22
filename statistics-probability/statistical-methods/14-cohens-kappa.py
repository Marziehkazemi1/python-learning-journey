import numpy as np
from sklearn.metrics import cohen_kappa_score, accuracy_score

# Expert labels
expert = np.array([
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1
])

# Model predictions
model = np.array([
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 1,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 0
])

# Calculate Accuracy
accuracy = accuracy_score(expert, model)

# Calculate Cohen's Kappa
kappa = cohen_kappa_score(expert, model)

print("Accuracy:", accuracy)
print("Cohen's Kappa:", kappa)
