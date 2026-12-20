import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error

rng = np.random.default_rng(42)

# Create data
X = np.linspace(-3, 3, 100).reshape(-1, 1)

y = X.ravel() ** 2 + rng.normal(0, 1, 100)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

degrees = [1, 2, 15]

for degree in degrees:

    model = make_pipeline(
        PolynomialFeatures(degree),
        LinearRegression()
    )

    model.fit(X_train, y_train)

    train_predictions = model.predict(X_train)
    test_predictions = model.predict(X_test)

    train_error = mean_squared_error(
        y_train, train_predictions
    )

    test_error = mean_squared_error(
        y_test, test_predictions
    )

    print(f"\nDegree: {degree}")
    print("Train Error:", train_error)
    print("Test Error:", test_error)
