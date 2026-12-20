# Number of successful predictions
successes = 9

# Number of failed predictions
failures = 1

# Model A and Model B probabilities
p_a = 0.7
p_b = 0.9

# Calculate likelihood

likelihood_a = (
    p_a ** successes *
    (1 - p_a) ** failures
)

likelihood_b = (
    p_b ** successes *
    (1 - p_b) ** failures
)

print("Likelihood A:", likelihood_a)
print("Likelihood B:", likelihood_b)

if likelihood_b > likelihood_a:
    print("Model B is more compatible with the observed data")
else:
    print("Model A is more compatible with the observed data")
