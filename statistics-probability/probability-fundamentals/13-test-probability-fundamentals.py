import pandas as pd

data = {
    "Module": [
        "M1", "M2", "M3", "M4", "M5",
        "M6", "M7", "M8", "M9", "M10",
        "M11", "M12", "M13", "M14", "M15"
    ],

    "LOC": [
        120, 450, 300, 80, 600,
        220, 700, 150, 500, 90,
        350, 800, 180, 400, 650
    ],

    "Complexity": [
        "Low", "High", "High", "Low", "High",
        "Medium", "High", "Low", "High", "Low",
        "Medium", "High", "Low", "Medium", "High"
    ],

    "Defect": [
        True, True, False, False, True,
        False, True, False, True, False,
        True, True, False, False, True
    ]
}

df = pd.DataFrame(data)

print(df)


p_defect = df["Defect"].mean()

print("P(Defect):", p_defect)

high_complexity = df[
    df["Complexity"] == "High"
]

print(high_complexity)

p_defect_given_high_complexity = (
    high_complexity["Defect"].mean()
)

print(
    "P(Defect | High Complexity):",
    p_defect_given_high_complexity
)

high_complexity_large_module = df[
    (df["Complexity"] == "High") &
    (df["LOC"] > 400)
]

print(high_complexity_large_module)

p_defect_given_both = (
    high_complexity_large_module["Defect"].mean()
)

print(
    "P(Defect | High Complexity and LOC > 400):",
    p_defect_given_both
)

results = pd.DataFrame({
    "Condition": [
        "All Modules",
        "High Complexity",
        "High Complexity + LOC > 400"
    ],

    "Probability": [
        p_defect,
        p_defect_given_high_complexity,
        p_defect_given_both
    ]
})

print(results)