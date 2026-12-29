from sklearn.preprocessing import OneHotEncoder

X = [
    ["Python"],
    ["Java"],
    ["JavaScript"],
    ["Python"]
]

encoder = OneHotEncoder(sparse_output=False)

X_encoded = encoder.fit_transform(X)

print(X_encoded)

print(encoder.categories_)