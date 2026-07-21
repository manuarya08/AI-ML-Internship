import pandas as pd
import numpy as np

df = pd.read_csv("uncleaned_data.csv")

ids = np.array(df["id"])

print("Minimum :", np.min(ids))
print("Maximum :", np.max(ids))
print("Mean    :", np.mean(ids))
print("Median  :", np.median(ids))
print("Std Dev :", np.std(ids))

print("Even IDs:")
print(ids[ids % 2 == 0])