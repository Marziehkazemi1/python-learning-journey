import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. Simulate Model Performance
# ==========================================

rng = np.random.default_rng(42)

model_a = rng.normal(0.80, 0.04, 30)
model_b = rng.normal(0.85, 0.04, 30)

model_a = np.clip(model_a, 0, 1)
model_b = np.clip(model_b, 0, 1)

# ==========================================
# 2. Calculate Sample Means
# ==========================================

mean_a = np.mean(model_a)
mean_b = np.mean(model_b)

observed_difference = mean_b - mean_a

print("Model A Mean:", round(mean_a, 3))
print("Model B Mean:", round(mean_b, 3))
print("Observed Difference:", round(observed_difference, 3))

# ==========================================
# 3. State the Hypotheses
# ==========================================

print("\nNull Hypothesis:")
print("H0: The population means are equal.")

print("\nAlternative Hypothesis:")
print("H1: The population means are different.")

# ==========================================
# 4. Visualize the Results
# ==========================================

results = pd.DataFrame({
    "F1_Score": np.concatenate([model_a, model_b]),
    "Model": ["Model A"] * 30 + ["Model B"] * 30
})

sns.boxplot(
    data=results,
    x="Model",
    y="F1_Score"
)

plt.title("Null Hypothesis: Model Comparison")
plt.show()
