import pandas as pd

df = pd.read_csv("Toyota_Modified_With_Location.csv")

print("Before Cleaning:")
print(df["Location"].unique())

df["Location"] = df["Location"].str.strip()

df["Location"] = df["Location"].str.title()

print("\nAfter Cleaning:")
print(df["Location"].unique())

print("\nCount by Location:")
print(df.groupby("Location").size())
