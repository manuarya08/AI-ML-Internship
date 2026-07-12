import pandas as pd

data = {
    "Name": ["Aman", "Rahul", "Priya"],
    "Age": [20, 21, 22],
    "Marks": [85, 90, 88]
}

df = pd.DataFrame(data)

print(df)
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())