# Solution: Exercise 2 (Eager & Lazy)
import polars as pl

orders = pl.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer": ["Indy", "Guide", "Sun", "Ryu", "Theo", "Guide", "Indy", "Aki"],
    "category": ["Books", "Games", "Books", "Snacks", "Games", "Snacks", "Games", "Books"],
    "amount":   [50.0, 120.0, 300.0, 80.0, 150.0, 20.0, 95.0, 210.0],
    "status":   ["Completed", "Pending", "Completed", "Refunded", "Completed", "Completed", "Completed", "Pending"],
})

# Step 1: Save orders to orders.csv
orders.write_csv("orders.csv")  # write the table to a file

# Step 2 (Eager): every line runs right away
df = pl.read_csv("orders.csv")  # read the whole file now
completed = df.filter(pl.col("status") == "Completed")  # keep only the completed orders
print(completed)  # a real table (in-between result)
# Output:
#   order_id  customer  category  amount  status
#   101       Indy      Books     50.0    Completed
#   103       Sun       Books     300.0   Completed
#   105       Theo      Games     150.0   Completed
#   106       Guide     Snacks    20.0    Completed
#   107       Indy      Games     95.0    Completed

eager_result = (
    completed.group_by("category")          # put rows with the same category together
    .agg(total=pl.col("amount").sum())      # add up the amounts in each group
    .sort("category")                       # sort A to Z
)
print(eager_result)
# Output:
#   category  total
#   Books     350.0
#   Games     245.0
#   Snacks    20.0

# Step 3 (Lazy): nothing runs until .collect()
query = (
    pl.scan_csv("orders.csv")                 # plan: read the file (not read yet)
    .filter(pl.col("status") == "Completed")  # plan: keep only the completed orders
    .group_by("category")                     # plan: group by category
    .agg(total=pl.col("amount").sum())        # plan: add up the amounts
    .sort("category")                         # plan: sort A to Z
)
print(query)  # before .collect(): a plan, not data

lazy_result = query.collect()  # run the whole plan now
print(lazy_result)  # after .collect(): a real table, same answer as eager

# Step 4: How many of the 5 columns does Polars read?
print(query.explain())  # show the plan Polars will actually run
# Answer: 3 (the line "PROJECT 3/5 COLUMNS"): category, amount and status
