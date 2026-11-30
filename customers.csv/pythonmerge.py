import pandas as pd

orders = pd.read_csv(r"C:\Users\Dell\Documents\clean_task\Cleaning and Aggregation\orders.csv")
customers = pd.read_csv("customer.csv")

orders = orders.drop_duplicates()
orders["amount"] = pd.to_numeric(orders["amount"], errors="coerce")
orders["amount"] = orders["amount"].fillna(orders["amount"].median())
orders["order_id"] = orders["order_id"].astype(str)

inner_join = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="inner",
)
print("Inner join rows:", len(inner_join))
print(inner_join)

left_join = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="left",
    indicator=True,
)
no_orders = left_join[left_join["_merge"] == "left_only"]
print("\nCustomers with no orders:")
print(no_orders["name"])

outer_join = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="outer",
    indicator=True,
)
unmatched = outer_join[outer_join["_merge"] == "left_only"]
print("\nOrders without customer:")
print(unmatched[["customer_id"]])

print("\nJoin Types:")
print("Inner join: Returns only matching rows from both datasets.")
print("Left join: Returns all rows from the left dataset and matching rows from the right.")
print("Outer join: Returns all rows from both datasets, including unmatched rows.")
