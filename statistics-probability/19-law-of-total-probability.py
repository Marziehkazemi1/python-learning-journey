import numpy as np

# Probability of selecting a module from each team
p_a = 0.5
p_b = 0.3
p_c = 0.2
# Conditional probability of defect
p_defective_given_a = 0.1
p_defective_given_b = 0.2
p_defective_given_c = 0.3
# Law of Total Probability
p_defective = (
    p_defective_given_a * p_a
    + p_defective_given_b * p_b
    + p_defective_given_c * p_c
)
print("P(Defective):", p_defective)


#numpy
team_probabilities = np.array([0.5, 0.3, 0.2])
defect_probabilities = np.array([0.1, 0.2, 0.3])
p_defective = np.sum(
    team_probabilities * defect_probabilities
)
print("Overall defect probability:", p_defective)