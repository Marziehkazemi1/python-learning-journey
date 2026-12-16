import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Simulate Model Performance
# ==========================================

rng = np.random.default_rng(42)

baseline = rng.normal(0.80, 0.04, 30)
new_model = rng.normal(0.85, 0.04, 30)

baseline = np.clip(baseline, 0, 1)
new_model = np.clip(new_model, 0, 1)

# ==========================================
# 2. Calculate Sample Means
# ==========================================

mean_baseline = baseline.mean()
mean_new = new_model.mean()

difference = mean_new - mean_baseline

print("Baseline Mean:", round(mean_baseline, 3))
print("New Model Mean:", round(mean_new, 3))
print("Observed Difference:", round(difference, 3))

# ==========================================
# 3. Define Hypotheses
# ==========================================

print("\nH0: New model performance equals baseline.")
print("H1: New model performance is greater than baseline.")

# ==========================================
# 4. Visualize
# ==========================================

results = pd.DataFrame({
    "F1_Score": np.concatenate([baseline, new_model]),
    "Model": ["Baseline"] * 30 + ["New Model"] * 30
})

sns.boxplot(
    data=results,
    x="Model",
    y="F1_Score"
)

plt.title("Baseline vs New Model")
plt.show()
