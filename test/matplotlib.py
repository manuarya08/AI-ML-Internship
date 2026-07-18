import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("uncleaned_data.csv")

# Bar Chart
state_count = df["address"].str.split(",").str[-1].str.strip().value_counts().head(5)

plt.figure(figsize=(6,4))
state_count.plot(kind="bar")
plt.title("Top 5 States")
plt.xlabel("State")
plt.ylabel("Customers")
plt.show()

# Histogram
plt.figure(figsize=(6,4))
plt.hist(df["id"], bins=10)
plt.title("Distribution of IDs")
plt.xlabel("ID")
plt.ylabel("Frequency")
plt.show()