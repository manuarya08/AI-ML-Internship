import pandas as pd
df = pd.read_csv("uncleaned_data.csv")
df["state"]=df["address"].str.strip(",").str[-1].str.strip()
state_count = df["state"].value_counts()
print("coustomer from each state",state_count)
print("top 5 states",state_count.head(5))