import numpy as np

# Prior probability
p_defective = 0.1
# Conditional probabilities
p_alert_given_defective = 0.8
p_alert_given_healthy = 0.1
# Probability of being healthy
p_healthy = 1 - p_defective
# Total probability of alert
p_alert = (
    p_alert_given_defective * p_defective
    + p_alert_given_healthy * p_healthy
)
# Bayes' Theorem
p_defective_given_alert = (
    p_alert_given_defective * p_defective
    / p_alert
)
print("P(Alert):", p_alert)
print(
    "P(Defective | Alert):",
    p_defective_given_alert
)


#numpy
# Prior probabilities
priors = np.array([0.1, 0.9])

# Likelihoods:
# P(Alert | Defective)
# P(Alert | Healthy)
likelihoods = np.array([0.8, 0.1])

# Numerator of Bayes' theorem
numerators = priors * likelihoods

# Evidence: P(Alert)
evidence = np.sum(numerators)

# Posterior probabilities
posterior = numerators / evidence

print("P(Defective | Alert):", posterior[0])
print("P(Healthy | Alert):", posterior[1])
print("Sum:", posterior.sum())