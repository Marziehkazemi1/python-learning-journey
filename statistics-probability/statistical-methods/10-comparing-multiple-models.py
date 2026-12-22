import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. Create dataset
# -----------------------------

data = pd.DataFrame({
    "Dataset": ["KC1", "PC1", "JM1", "MC1", "CM1"],
    "CNN": [0.80, 0.75, 0.82, 0.70, 0.78],
    "Transformer": [0.82, 0.78, 0.80, 0.74, 0.79],
    "Hybrid": [0.85, 0.81, 0.84, 0.77, 0.82]
})

print(data)

# -----------------------------
# 2. Calculate mean performance
# -----------------------------

models = ["CNN", "Transformer", "Hybrid"]

mean_scores = data[models].mean()

print("\nMean F1 Scores:")
print(mean_scores)

# -----------------------------
# 3. Calculate standard deviation
# -----------------------------

std_scores = data[models].std()

print("\nStandard Deviation:")
print(std_scores)

# -----------------------------
# 4. Compare Hybrid with CNN
# -----------------------------

data["Hybrid_CNN_Difference"] = data["Hybrid"] - data["CNN"]

print("\nHybrid - CNN Differences:")
print(data["Hybrid_CNN_Difference"])

mean_difference = data["Hybrid_CNN_Difference"].mean()

print("\nMean Difference:", mean_difference)

# -----------------------------
# 5. Visualize model performance
# -----------------------------

melted_data = data.melt(
    id_vars="Dataset",
    value_vars=models,
    var_name="Model",
    value_name="F1"
)

sns.barplot(
    data=melted_data,
    x="Dataset",
    y="F1",
    hue="Model"
)

plt.title("Model Performance Across Datasets")
plt.ylim(0, 1)
plt.show()

# -----------------------------
# 6. Visualize mean performance
# -----------------------------

sns.barplot(x=mean_scores.index, y=mean_scores.values)

plt.title("Mean F1 Score of Models")
plt.ylabel("Mean F1")
plt.ylim(0, 1)
plt.show()
