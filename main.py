import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("data.csv")

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Remove duplicates
df = df.drop_duplicates()

# Create histogram
plt.hist(df["Age"])
plt.xlabel("Age")
plt.ylabel("Count")
plt.title("Age Distribution")

plt.show()