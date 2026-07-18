import pandas as pd
df = pd.read_csv("uncleaned_data.csv")
print("total missing no :",df.isnull().sum())
print("percentange of missing no :",(df.isnull().sum() / len(df)) * 100)
for column in df.columns:
    if df[column].dtype =="object":
         df[column].fillna(df[column].mode()[0], inplace=True)
    else:
         df[column].fillna(df[column].made(), inplace=True)
         print("\nMissing value after cleaning:",df.isnull().sum())