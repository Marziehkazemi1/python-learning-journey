import pandas as pd

data = {
    "LOC": [120, 450, 200, 800, 300],
    "Complexity": [5, 18, 7, 35, 12],
    "Methods": [8, 20, 12, 30, 15],
    "Defect": [0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

print(df)

X = df.drop("Defect", axis=1)

y = df["Defect"]

print(X)
print(y)

print(X.shape)
print(y.shape)