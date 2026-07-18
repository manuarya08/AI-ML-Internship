import pandas as pd

df = pd.read_csv("uncleaned_data.csv")

df["signup_date"] = pd.to_datetime(df["signup_date"])

print("Earliest Date:", df["signup_date"].min())
print("Latest Date:", df["signup_date"].max())

print("\nUsers Signed Up Each Year:")
print(df["signup_date"].dt.year.value_counts().sort_index())