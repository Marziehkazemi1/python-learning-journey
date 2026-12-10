import numpy as np

#independed
# Probability of test failures
p_a = 0.2
p_b = 0.1
# Independent events
p_both = p_a * p_b
print("P(A):", p_a)
print("P(B):", p_b)
print("P(A ∩ B):", p_both)

#depended
# Number of modules
total = 10
defective = 4
# First selection
p_a = defective / total
# Second selection without replacement
p_b_given_a = (defective - 1) / (total - 1)
# Multiplication rule
p_both = p_a * p_b_given_a
print("P(A):", p_a)
print("P(B | A):", p_b_given_a)
print("P(A ∩ B):", p_both)


#numpy
rng = np.random.default_rng(42)
n_simulations = 1_000_000
# Simulate two independent tests
test_a = rng.random(n_simulations) < 0.2
test_b = rng.random(n_simulations) < 0.1
# Both tests fail
both_failed = test_a & test_b
# Empirical probability
empirical_probability = both_failed.mean()
# Theoretical probability
theoretical_probability = 0.2 * 0.1
print("Theoretical:", theoretical_probability)
print("Empirical:", empirical_probability)