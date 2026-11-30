import pandas as pd


df = pd.read_csv("orders.csv")


print(df)


missing = df.isna().sum()
print("Missing:")
print(missing)


duplicates = df.duplicated().sum()
print("Duplicates:", duplicates)


df = df.drop_duplicates()


median_value = df["amount"].median()
df["amount"] = df["amount"].fillna(median_value)


print("Median used:", median_value)


df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)


result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)


print(result)