import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Possible number of bugs
x_values = np.array([0, 1, 2, 3])

# Probability of each value
probabilities = np.array([0.4, 0.3, 0.2, 0.1])

# Check probability values
valid_probabilities = np.all(
    (probabilities >= 0) &
    (probabilities <= 1)
)

# Check total probability
valid_sum = np.isclose(probabilities.sum(), 1)

print("Valid probability values:", valid_probabilities)
print("Sum of probabilities:", probabilities.sum())
print("Valid PMF:", valid_probabilities and valid_sum)

pmf_df = pd.DataFrame({
    "Number_of_Bugs": x_values,
    "Probability": probabilities
})

print(pmf_df)


# P(X = 2)

p_x_equals_2 = probabilities[x_values == 2].sum()

print("P(X = 2):", p_x_equals_2)


expected_value = np.sum(
    x_values * probabilities
)

print("Expected Number of Bugs:", expected_value)


plt.figure(figsize=(8, 5))

plt.bar(
    x_values,
    probabilities,
    width=0.6,
    edgecolor="black"
)

plt.title("Probability Mass Function (PMF)")
plt.xlabel("Number of Bugs")
plt.ylabel("Probability")

plt.xticks(x_values)
plt.ylim(0, 0.5)

plt.grid(axis="y", alpha=0.3)

plt.show()
