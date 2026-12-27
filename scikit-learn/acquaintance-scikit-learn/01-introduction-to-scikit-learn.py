import numpy as np
from sklearn.linear_model import LogisticRegression

# 1. Create dataset
X = np.array([
    [100, 5],
    [500, 25],
    [200, 8],
    [700, 40],
    [300, 12],
    [900, 50],
    [150, 6],
    [800, 45]
])

# 2. Create labels
y = np.array([
    0, 1, 0, 1, 0, 1, 0, 1
])

# 3. Create an estimator
model = LogisticRegression()

# 4. Train the model
model.fit(X, y)

# 5. Predict a new sample
new_module = np.array([[600, 30]])

prediction = model.predict(new_module)

# 6. Predict probabilities
probabilities = model.predict_proba(new_module)

print("Prediction:", prediction)
print("Probabilities:", probabilities)
