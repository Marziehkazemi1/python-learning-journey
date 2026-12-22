import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# F1 scores on the same 10 datasets
cnn = np.array([
    0.70, 0.72, 0.75, 0.74, 0.78,
    0.73, 0.76, 0.71, 0.77, 0.74
])

hybrid = np.array([
    0.75, 0.77, 0.80, 0.79, 0.83,
    0.78, 0.81, 0.76, 0.82, 0.79
])

# Calculate mean scores
cnn_mean = cnn.mean()
hybrid_mean = hybrid.mean()

# Calculate mean difference
mean_difference = hybrid_mean - cnn_mean

print("CNN Mean:", cnn_mean)
print("Hybrid Mean:", hybrid_mean)
print("Mean Difference:", mean_difference)

# Visualize results
results = pd.DataFrame({
    "CNN": cnn,
    "Hybrid": hybrid
})

sns.boxplot(data=results)

plt.title("CNN vs Hybrid Performance")
plt.ylabel("F1 Score")
plt.show()
