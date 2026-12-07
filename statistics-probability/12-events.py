from itertools import product

sample_space = {1, 2, 3, 4, 5, 6}
# Event: Even numbers
event_even = {2, 4, 6}
# Event: Numbers greater than 4
event_greater_than_4 = {5, 6}
print("Sample Space:", sample_space)
print("Even Event:", event_even)
print("Greater than 4:", event_greater_than_4)
print(event_even.issubset(sample_space))


sample_space = {1, 2, 3, 4, 5, 6}
event_even = {2, 4, 6}
probability = len(event_even) / len(sample_space)
print("Probability:", probability)
print("Percentage:", probability * 100)


sample_space = set(range(1, 7))
event_even = {
    outcome
    for outcome in sample_space
    if outcome % 2 == 0
}
event_greater_than_4 = {
    outcome
    for outcome in sample_space
    if outcome > 4
}
print(event_even)
print(event_greater_than_4)



test_results = ["Pass", "Fail"]
sample_space = list(product(test_results, repeat=5))

# Event: Exactly two tests fail
event_exactly_two_failures = [
    outcome
    for outcome in sample_space
    if outcome.count("Fail") == 2
]
probability = (
    len(event_exactly_two_failures) / len(sample_space)
)
print("Total outcomes:", len(sample_space))
print("Event outcomes:", len(event_exactly_two_failures))
print("Probability:", probability)