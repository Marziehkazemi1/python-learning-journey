import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(42)

# Create training data
X = np.linspace(-3, 3, 30).reshape(-1, 1)

y = X.ravel() ** 2 + rng.normal(0, 1, 30)

# Create test data
X_test = np.linspace(-3, 3, 100).reshape(-1, 1)

# Different model complexities
degrees = [1, 2, 15]

plt.figure(figsize=(12, 5))

for i, degree in enumerate(degrees, 1):

    model = make_pipeline(
        PolynomialFeatures(degree),
        LinearRegression()
    )

    model.fit(X, y)

    predictions = model.predict(X_test)

    plt.subplot(1, 3, i)

    plt.scatter(X, y, label="Training Data")
    plt.plot(X_test, predictions, color="red")

    plt.title(f"Polynomial Degree {degree}")
    plt.legend()

plt.tight_layout()
plt.show()
