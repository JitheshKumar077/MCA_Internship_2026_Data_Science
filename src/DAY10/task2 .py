import pandas as pd

df = pd.read_csv("AAPL.csv")

print(df.dtypes)

df["Price"] = "$" + df["Close Price"].astype(str)
print(df[["Price"]].head())
print(df.dtypes)


df["Price"] = df["Price"].str.replace("$", "", regex=False).astype(float)


df["Date"] = pd.to_datetime(df["Date"])

print(df.dtypes)
