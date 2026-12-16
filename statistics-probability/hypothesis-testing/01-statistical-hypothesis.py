import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. Simulate Model Performance
# ==========================================

rng = np.random.default_rng(42)

model_a_scores = rng.normal(
    loc=0.82,
    scale=0.04,
    size=30
)

model_b_scores = rng.normal(
    loc=0.87,
    scale=0.04,
    size=30
)

# Keep scores within valid F1 range
model_a_scores = np.clip(model_a_scores, 0, 1)
model_b_scores = np.clip(model_b_scores, 0, 1)

# ==========================================
# 2. Calculate Sample Statistics
# ==========================================

mean_a = np.mean(model_a_scores)
mean_b = np.mean(model_b_scores)

difference = mean_b - mean_a

print("Model A Mean F1:", round(mean_a, 3))
print("Model B Mean F1:", round(mean_b, 3))
print("Observed Difference:", round(difference, 3))

# ==========================================
# 3. Visualize Results
# ==========================================

results = pd.DataFrame({
    "F1_Score": np.concatenate([
        model_a_scores,
        model_b_scores
    ]),
    "Model": ["Model A"] * 30 + ["Model B"] * 30
})

sns.boxplot(
    data=results,
    x="Model",
    y="F1_Score"
)

plt.title("Model Performance Comparison")
plt.show()
