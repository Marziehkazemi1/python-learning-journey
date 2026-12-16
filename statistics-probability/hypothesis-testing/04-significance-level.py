import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Significance level
alpha = 0.05

# Hypothetical p-values
p_values = [0.001, 0.02, 0.04, 0.05, 0.08, 0.12, 0.30]

results = []

for p_value in p_values:

    if p_value <= alpha:
        decision = "Reject H0"
    else:
        decision = "Fail to reject H0"

    results.append({
        "P-value": p_value,
        "Alpha": alpha,
        "Decision": decision
    })

df = pd.DataFrame(results)

print(df)

# Visualization
plt.figure(figsize=(10, 5))

sns.barplot(
    data=df,
    x="P-value",
    y="P-value",
    hue="Decision",
    palette="Set2",
    legend=False
)

plt.axhline(
    y=alpha,
    color="red",
    linestyle="--",
    label=f"Alpha = {alpha}"
)

plt.title("P-value vs Significance Level")
plt.ylabel("P-value")
plt.legend()
plt.tight_layout()
plt.show()