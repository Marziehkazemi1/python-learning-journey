from itertools import product
import numpy as np

probability_a = 0.5
probability_b = 1 / 6
probability_intersection = probability_a * probability_b
print("P(A):", probability_a)
print("P(B):", probability_b)
print("P(A and B):", probability_intersection)



coin = ["H", "T"]
dice = range(1, 7)
sample_space = list(product(coin, dice))
event_a = {
    outcome
    for outcome in sample_space
    if outcome[0] == "H"
}
event_b = {
    outcome
    for outcome in sample_space
    if outcome[1] == 6
}
intersection = event_a & event_b
p_a = len(event_a) / len(sample_space)
p_b = len(event_b) / len(sample_space)
p_intersection = len(intersection) / len(sample_space)
print("P(A):", p_a)
print("P(B):", p_b)
print("P(A intersection B):", p_intersection)
print(
    "Independent:",
    abs(p_intersection - p_a * p_b) < 1e-10
)


probability_a = 0.1
probability_b_given_a = 0.5
probability_intersection = (
    probability_a * probability_b_given_a
)
print("P(A and B):", probability_intersection)



rng = np.random.default_rng(42)
number_of_simulations = 100_000
failure_a = rng.random(number_of_simulations) < 0.1
failure_b = rng.random(number_of_simulations) < 0.2
both_fail = failure_a & failure_b
empirical_probability = both_fail.mean()
theoretical_probability = 0.1 * 0.2
print("Empirical:", empirical_probability)
print("Theoretical:", theoretical_probability)



rng = np.random.default_rng(42)
n = 100_000
failure_a = rng.random(n) < 0.1
failure_b_probability = np.where(
    failure_a,
    0.5,
    0.1
)
failure_b = (
    rng.random(n) < failure_b_probability
)
both_fail = failure_a & failure_b
print("P(A):", failure_a.mean())
print("P(B):", failure_b.mean())
print("P(A and B):", both_fail.mean())
print(
    "P(B | A):",
    failure_b[failure_a].mean()
)