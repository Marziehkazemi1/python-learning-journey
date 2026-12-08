import pandas as pd

# Number of software modules
total = 100
# Events
high_complexity = 30
high_loc = 20
both = 10
# Probabilities
p_a = high_complexity / total
p_b = high_loc / total
p_intersection = both / total
# General Addition Rule
p_union = p_a + p_b - p_intersection
print("P(A):", p_a)
print("P(B):", p_b)
print("P(A ∩ B):", p_intersection)
print("P(A ∪ B):", p_union)


# IDs of modules
A = set(range(1, 31))
B = set(range(21, 41))
# Union and intersection
union = A | B
intersection = A & B
print("A:", len(A))
print("B:", len(B))
print("A ∩ B:", len(intersection))
print("A ∪ B:", len(union))
probability = len(union) / 100
print("P(A ∪ B):", probability)