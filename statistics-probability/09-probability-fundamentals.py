import numpy as np

# Total possible outcomes
total_outcomes = 6
# Favorable outcomes: even numbers
favorable_outcomes = 3
probability = favorable_outcomes / total_outcomes
print("Probability:", probability)
print("Percentage:", probability * 100)


total_experiments = 100
failure_count = 20
empirical_probability = failure_count / total_experiments
print("Failure Probability:", empirical_probability)
print("Percentage:", empirical_probability * 100)



rng = np.random.default_rng(seed=42)

# Simulate 10000 dice rolls
rolls = rng.integers(1, 7, size=10000)

# Count occurrences of number 4
count_four = np.sum(rolls == 4)

# Calculate empirical probability
probability_four = count_four / len(rolls)

print("Number of 4s:", count_four)
print("Empirical Probability:", probability_four)
print("Theoretical Probability:", 1 / 6)
