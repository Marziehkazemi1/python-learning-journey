from itertools import product

sample_space = {1, 2, 3, 4, 5, 6}
event_a = {2, 4, 6}
event_b = {4, 5, 6}
union_event = event_a | event_b
intersection_event = event_a & event_b
print("Union:", union_event)
print("Intersection:", intersection_event)


union_event = event_a | event_b
probability_union = len(union_event) / len(sample_space)
print("P(A union B):", probability_union)


probability_a = 3 / 6
probability_b = 3 / 6
probability_intersection = 2 / 6
probability_union = (
    probability_a
    + probability_b
    - probability_intersection
)
print("P(A):", probability_a)
print("P(B):", probability_b)
print("P(A intersection B):", probability_intersection)
print("P(A union B):", probability_union)



dice = range(1, 7)
sample_space = set(product(dice, repeat=2))
event_a = {
    outcome
    for outcome in sample_space
    if sum(outcome) == 7
}

event_b = {
    outcome
    for outcome in sample_space
    if outcome[0] == 4
}

union_event = event_a | event_b
intersection_event = event_a & event_b
p_a = len(event_a) / len(sample_space)
p_b = len(event_b) / len(sample_space)
p_intersection = len(intersection_event) / len(sample_space)
p_union = len(union_event) / len(sample_space)
print("P(A):", p_a)
print("P(B):", p_b)
print("P(A intersection B):", p_intersection)
print("P(A union B):", p_union)