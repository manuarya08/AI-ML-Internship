import pandas as pd
df = pd.read_csv("uncleaned_data.csv")
print("first rows",df.head(5))
print("\nlast rows",df.tail(5))
print("\nshape",df.shape)
print("\ndata type:",df.dtype)