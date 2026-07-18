import pandas as pd
df = pd.read_csv("uncleaned_data.csv")
df["full_name"]=df["full_name"].str.strip().str.title()
print(df.head())