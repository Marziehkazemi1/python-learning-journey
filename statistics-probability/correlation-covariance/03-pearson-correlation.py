import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. Create Dataset
# ==========================================

data = pd.DataFrame({
    "LOC": [100, 200, 300, 400, 500],
    "Defects": [1, 2, 3, 4, 5]
})

# ==========================================
# 2. Calculate Pearson Correlation
# ==========================================

pearson_corr = data["LOC"].corr(
    data["Defects"],
    method="pearson"
)

print("Pearson Correlation:", pearson_corr)

# ==========================================
# 3. Calculate Manually
# ==========================================

x = data["LOC"].to_numpy()
y = data["Defects"].to_numpy()

x_mean = np.mean(x)
y_mean = np.mean(y)

numerator = np.sum(
    (x - x_mean) * (y - y_mean)
)

denominator = np.sqrt(
    np.sum((x - x_mean) ** 2) *
    np.sum((y - y_mean) ** 2)
)

manual_corr = numerator / denominator

print("Manual Pearson Correlation:", manual_corr)

# ==========================================
# 4. Visualize Relationship
# ==========================================

sns.regplot(
    data=data,
    x="LOC",
    y="Defects"
)

plt.title("Pearson Correlation: LOC vs Defects")
plt.show()
