import pandas as pd

sample_space = {1, 2, 3, 4, 5, 6}
# A: Number greater than 3
event_a = {4, 5, 6}
# B: Even number
event_b = {2, 4, 6}
intersection = event_a & event_b
# P(B | A)
conditional_probability = (
    len(intersection) / len(event_a)
)
print("P(B | A):", conditional_probability)


probability_a = 3 / 6
probability_intersection = 2 / 6
probability_b_given_a = (
    probability_intersection / probability_a
)
print("P(B | A):", probability_b_given_a)


#pandas

data = {
    "Defective": [True] * 16 + [True] * 4
                 + [False] * 8 + [False] * 72,

    "Alert": [True] * 16 + [False] * 4
             + [True] * 8 + [False] * 72
}
df = pd.DataFrame(data)
# P(Alert | Defective)
p_alert_given_defective = (
    df.loc[df["Defective"], "Alert"].mean()
)
# P(Defective | Alert)
p_defective_given_alert = (
    df.loc[df["Alert"], "Defective"].mean()
)
print(
    "P(Alert | Defective):",
    p_alert_given_defective
)
print(
    "P(Defective | Alert):",
    p_defective_given_alert
)



data = {
    "Defective": [True] * 16 + [True] * 4
                 + [False] * 8 + [False] * 72,

    "Alert": [True] * 16 + [False] * 4
             + [True] * 8 + [False] * 72
}
df = pd.DataFrame(data)
conditional_table = pd.crosstab(
    df["Defective"],
    df["Alert"],
    normalize="index"
)
print(conditional_table)



p_defective = df["Defective"].mean()
p_defective_given_alert = (
    df.loc[df["Alert"], "Defective"].mean()
)
print("P(Defective):", p_defective)
print(
    "P(Defective | Alert):",
    p_defective_given_alert
)