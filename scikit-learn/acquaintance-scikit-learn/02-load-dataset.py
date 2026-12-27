from sklearn.datasets import load_breast_cancer

dataset = load_breast_cancer()

print(dataset)

X = dataset.data
y = dataset.target

print("x:", X)
print("y:", y)

print("X shape:", X.shape)
print("y shape:", y.shape)

#show feature name
print(dataset.feature_names)

#show label
print(dataset.target_names)