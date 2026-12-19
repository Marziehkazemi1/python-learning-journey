import numpy as np
import pandas as pd

# ==========================================
# 1. Create Software Dataset
# ==========================================

data = pd.DataFrame({
    "ModuleType": [
        "Backend", "Backend", "Backend", "Backend",
        "Frontend", "Frontend", "Frontend", "Frontend"
    ],
    "Defect": [
        1, 1, 0, 0,
        1, 0, 0, 0
    ],
    "ExecutionTime": [
        110, 115, 105, 100,
        120, 110, 105, 100
    ],
    "Model": [
        "CNN", "CNN", "CNN", "CNN",
        "Transformer", "Transformer", "Transformer", "Transformer"
    ],
    "F1": [
        0.78, 0.80, 0.82, 0.79,
        0.83, 0.85, 0.86, 0.84
    ]
})

print(data)

# ==========================================
# 2. Chi-square: Module Type vs Defect
# ==========================================

observed = pd.crosstab(
    data["ModuleType"],
    data["Defect"]
)

print("\nObserved Frequencies:")
print(observed)

row_totals = observed.sum(axis=1)
col_totals = observed.sum(axis=0)
grand_total = observed.values.sum()

expected = np.outer(
    row_totals,
    col_totals
) / grand_total

chi_square = np.sum(
    (observed.values - expected) ** 2 / expected
)

print("\nChi-square Statistic:", chi_square)

# ==========================================
# 3. ANOVA: Compare Model F1
# ==========================================

cnn = data[data["Model"] == "CNN"]["F1"].values

transformer = data[
    data["Model"] == "Transformer"
]["F1"].values

groups = [cnn, transformer]

overall_mean = data["F1"].mean()

# Between-group variation
ss_between = sum(
    len(group) * (group.mean() - overall_mean) ** 2
    for group in groups
)

# Within-group variation
ss_within = sum(
    ((group - group.mean()) ** 2).sum()
    for group in groups
)

df_between = len(groups) - 1
df_within = len(data) - len(groups)

ms_between = ss_between / df_between
ms_within = ss_within / df_within

f_statistic = ms_between / ms_within

print("\nANOVA F Statistic:", f_statistic)
