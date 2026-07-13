import pandas as pd

df = pd.read_csv("data/processed/Superstore_Cleaned.csv",parse_dates=["order_date", "ship_date"])

df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month_name()
df["day"] = df["order_date"].dt.day
df["quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)

# calculate shipping duration
df["shipping_duration"] = (df["ship_date"] - df["order_date"]).dt.days

# create a new column for profit margin
df["profit_margin"] = (df["profit"] / df["sales"])*100

# rename column
df["order_value"] = df["sales"]


df.to_csv("data/processed/Superstore_Featured.csv", index=False)