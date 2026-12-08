import numpy as np

# Possible values of random variable X
values = [0, 1, 2, 3]
# Probability of each value
probabilities = [0.50, 0.30, 0.15, 0.05]
# Check total probability
total_probability = sum(probabilities)
print("Total probability:", total_probability)
# Probability of exactly 2 errors
p_exactly_2 = probabilities[2]
print("P(X = 2):", p_exactly_2)
# Probability of at least 1 error
p_at_least_1 = sum(probabilities[1:])
print("P(X >= 1):", p_at_least_1)


#numpy
values = np.array([0, 1, 2, 3])
probabilities = np.array([
    0.50,
    0.30,
    0.15,
    0.05
])

# Check probability distribution
print("Sum:", probabilities.sum())
# Expected value
expected_value = np.sum(values * probabilities)
print("Expected value:", expected_value)