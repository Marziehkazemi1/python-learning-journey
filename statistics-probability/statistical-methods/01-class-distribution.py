import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Create a sample software dataset

data = pd.DataFrame({
    "Defect": [0] * 900 + [1] * 100
})

# Count each class

class_counts = data["Defect"].value_counts()

print("Class Counts:")
print(class_counts)

# Calculate percentages

class_percentages = (
    data["Defect"].value_counts(normalize=True) * 100
)

print("\nClass Percentages:")
print(class_percentages)

# Visualize class distribution

sns.countplot(
    data=data,
    x="Defect"
)

plt.title("Class Distribution")
plt.xlabel("Defect Class")
plt.ylabel("Number of Modules")
plt.show()
