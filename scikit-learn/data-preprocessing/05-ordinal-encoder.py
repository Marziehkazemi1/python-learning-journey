from sklearn.preprocessing import OrdinalEncoder

# Categorical feature
X = [
    ["Low"],
    ["High"],
    ["Medium"],
    ["Low"],
    ["High"]
]

# Define the correct order
categories = [["Low", "Medium", "High"]]

# Create encoder
encoder = OrdinalEncoder(categories=categories)

# Fit and transform
X_encoded = encoder.fit_transform(X)

print(X_encoded)