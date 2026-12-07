import numpy as np

sample_space = {1, 2, 3, 4, 5, 6}
event_even = {2, 4, 6}
complement_event = sample_space - event_even
print("Event:", event_even)
print("Complement:", complement_event)


sample_space = {1, 2, 3, 4, 5, 6}
event_even = {2, 4, 6}
probability_event = len(event_even) / len(sample_space)
probability_complement = 1 - probability_event
print("P(A):", probability_event)
print("P(A complement):", probability_complement)


sample_space = {1, 2, 3, 4, 5, 6}
event_a = {2, 4, 6}
event_a_complement = sample_space - event_a
# Union
union_result = event_a | event_a_complement
# Intersection
intersection_result = event_a & event_a_complement
print("Union:", union_result)
print("Intersection:", intersection_result)
print("Union equals sample space:", union_result == sample_space)
print("Intersection is empty:", len(intersection_result) == 0)


number_of_tests = 5
failure_probability = 0.1
success_probability = 1 - failure_probability
# Probability that all tests pass
probability_none_fail = success_probability ** number_of_tests
# Probability that at least one test fails
probability_at_least_one_fail = 1 - probability_none_fail
print("P(None Fail):", probability_none_fail)
print("P(At least one Fail):", probability_at_least_one_fail)



rng = np.random.default_rng(42)
number_of_simulations = 100_000
number_of_tests = 5
failure_probability = 0.1
results = rng.random(
    (number_of_simulations, number_of_tests)
) < failure_probability
# At least one failure in each simulation
at_least_one_fail = results.any(axis=1)
empirical_probability = at_least_one_fail.mean()
theoretical_probability = (
    1 - (1 - failure_probability) ** number_of_tests
)
print("Empirical Probability:", empirical_probability)
print("Theoretical Probability:", theoretical_probability)