import pandas as pd

data = pd.DataFrame({
    "Complexity": [
        "High", "High", "High", "High",
        "High", "Low", "Low", "Low",
        "Low", "Low"
    ],
    "Defect": [
        1, 1, 0, 0, 0,
        0, 0, 0, 0, 1
    ]
})

# Prior Probability

prior = data["Defect"].mean()

# Posterior Probability

high_complexity = data[
    data["Complexity"] == "High"
]

posterior = high_complexity["Defect"].mean()

print("Prior Probability:", prior)

print("Posterior Probability:", posterior)
