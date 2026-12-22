# Exercise 2: Eager & Lazy
# Find the total amount of "Completed" orders for each category, sorted by category.
import polars as pl

orders = pl.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer": ["Indy", "Guide", "Sun", "Ryu", "Theo", "Guide", "Indy", "Aki"],
    "category": ["Books", "Games", "Books", "Snacks", "Games", "Snacks", "Games", "Books"],
    "amount":   [50.0, 120.0, 300.0, 80.0, 150.0, 20.0, 95.0, 210.0],
    "status":   ["Completed", "Pending", "Completed", "Refunded", "Completed", "Completed", "Completed", "Pending"],
})

# Step 1: Save orders to orders.csv.
# Your code here:


# Step 2 (Eager): Use read_csv. Print the table after the filter,
# then print the final result.
# Your code here:


# Step 3 (Lazy): Use scan_csv. Print the query before and after .collect().
# Your code here:

# Step 4 (Optional): Print query.explain().
# Your code here:
