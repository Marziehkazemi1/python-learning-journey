from itertools import product

sample_space = {1, 2, 3, 4, 5, 6}
print("Sample Space:", sample_space)
print("Number of outcomes:", len(sample_space))


coin = ["H", "T"]
sample_space = list(product(coin, repeat=2))
print(sample_space)
print("Number of outcomes:", len(sample_space))


dice = [1, 2, 3, 4, 5, 6]
sample_space = list(product(dice, repeat=2))
print("Sample Space:", sample_space)
print("Number of outcomes:", len(sample_space))