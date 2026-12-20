import numpy as np

# Observed data
successes = 8
total = 10

# Possible probabilities
probabilities = np.linspace(0.01, 0.99, 99)

# Calculate likelihood for each probability
likelihoods = []

for p in probabilities:

    likelihood = (
        p ** successes *
        (1 - p) ** (total - successes)
    )

    likelihoods.append(likelihood)

# Find the probability with maximum likelihood
best_index = np.argmax(likelihoods)

best_probability = probabilities[best_index]

print("Best probability:", best_probability)
