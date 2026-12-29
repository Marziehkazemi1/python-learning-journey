from sklearn.preprocessing import LabelEncoder

# Original target labels
y = ["Bug", "No Bug", "Bug", "No Bug", "Bug"]

# Create encoder
encoder = LabelEncoder()

# Encode labels
y_encoded = encoder.fit_transform(y)

print("Original:", y)
print("Encoded:", y_encoded)

print("Classes:", encoder.classes_)