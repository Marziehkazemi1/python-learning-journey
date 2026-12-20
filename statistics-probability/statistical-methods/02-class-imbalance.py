import pandas as pd

data = pd.DataFrame({
    "Defect": [0] * 900 + [1] * 100
})

print(data["Defect"].value_counts())

print(data["Defect"].value_counts(normalize=True) * 100)
