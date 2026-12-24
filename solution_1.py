# Solution: Exercise 1 (Sales Report)
import polars as pl

orders = pl.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer": ["Indy", "Guide", "Sun", "Ryu", "Theo", "Guide", "Indy", "Aki"],
    "category": ["Books", "Games", "Books", "Snacks", "Games", "Snacks", "Games", "Books"],
    "amount":   [50.0, 120.0, 300.0, 80.0, 150.0, 20.0, 95.0, 210.0],
    "status":   ["Completed", "Pending", "Completed", "Refunded", "Completed", "Completed", "Completed", "Pending"],
})

# Step 1: Use describe(). What is the largest amount?
print(orders.describe())  # show count, mean, min, max and more for every column
# Answer: 300.0 (the "max" row of the amount column)

# Step 2: Add a column amount_with_vat
step2 = orders.with_columns(                  # keep every column and add a new one
    amount_with_vat=pl.col("amount") * 1.07,  # new column = amount x 1.07
)
print(step2)
# Output:
#   order_id  customer  category  amount  status     amount_with_vat
#   101       Indy      Books     50.0    Completed  53.5
#   102       Guide     Games     120.0   Pending    128.4
#   103       Sun       Books     300.0   Completed  321.0
#   104       Ryu       Snacks    80.0    Refunded   85.6
#   105       Theo      Games     150.0   Completed  160.5
#   106       Guide     Snacks    20.0    Completed  21.4
#   107       Indy      Games     95.0    Completed  101.65
#   108       Aki       Books     210.0   Pending    224.7

# Step 3: Keep only the "Completed" orders
step3 = step2.filter(                 # keep only the rows where the condition is true
    pl.col("status") == "Completed",  # the condition: status is exactly "Completed"
)
print(step3)
# Output:
#   order_id  customer  category  amount  status     amount_with_vat
#   101       Indy      Books     50.0    Completed  53.5
#   103       Sun       Books     300.0   Completed  321.0
#   105       Theo      Games     150.0   Completed  160.5
#   106       Guide     Snacks    20.0    Completed  21.4
#   107       Indy      Games     95.0    Completed  101.65

# Step 4: Add a column size
step4 = step3.with_columns(           # keep every column and add a new one
    size=pl.when(pl.col("amount") > 100)  # if amount is more than 100
    .then(pl.lit("High"))             # write "High" (pl.lit means plain text)
    .otherwise(pl.lit("Normal")),     # if not, write "Normal"
)
print(step4)
# Output:
#   order_id  customer  category  amount  status     amount_with_vat  size
#   101       Indy      Books     50.0    Completed  53.5             Normal
#   103       Sun       Books     300.0   Completed  321.0            High
#   105       Theo      Games     150.0   Completed  160.5            High
#   106       Guide     Snacks    20.0    Completed  21.4             Normal
#   107       Indy      Games     95.0    Completed  101.65           Normal

# Step 5: Total, average and number of orders for each category
step5 = (
    step4.group_by("category")          # put rows with the same category together
    .agg(                               # calculate one value per group
        total=pl.col("amount").sum(),     # add up the amounts
        average=pl.col("amount").mean(),  # average amount
        orders=pl.len(),                  # count the rows
    )
    .sort("category")                   # sort A to Z (group order is random)
)
print(step5)
# Output:
#   category  total  average  orders
#   Books     350.0  175.0    2
#   Games     245.0  122.5    2
#   Snacks    20.0   20.0     1

# Bonus: steps 2-5 as one chain
report = (
    orders                                              # start from the full table
    .with_columns(amount_with_vat=pl.col("amount") * 1.07)  # step 2
    .filter(pl.col("status") == "Completed")            # step 3
    .with_columns(                                      # step 4
        size=pl.when(pl.col("amount") > 100)
        .then(pl.lit("High"))
        .otherwise(pl.lit("Normal")),
    )
    .group_by("category")                               # step 5
    .agg(
        total=pl.col("amount").sum(),
        average=pl.col("amount").mean(),
        orders=pl.len(),
    )
    .sort("category")
)
print(report)  # same table as step 5
