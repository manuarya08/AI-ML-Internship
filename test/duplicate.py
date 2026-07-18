import pandas as pd
df = pd.read_csv("uncleaned_data.csv")
print("rows before:",len(df))
print("duplicate row",df[df.duplicated()])
df.drop_duplicates(inplace=True)
print("rows after:", len(df))