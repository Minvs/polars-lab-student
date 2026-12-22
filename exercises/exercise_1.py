# Exercise 1: Sales Report
# Print the table after each step. Steps 3-5 use the result from the step before.
import polars as pl

orders = pl.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer": ["Indy", "Guide", "Sun", "Ryu", "Theo", "Guide", "Indy", "Aki"],
    "category": ["Books", "Games", "Books", "Snacks", "Games", "Snacks", "Games", "Books"],
    "amount":   [50.0, 120.0, 300.0, 80.0, 150.0, 20.0, 95.0, 210.0],
    "status":   ["Completed", "Pending", "Completed", "Refunded", "Completed", "Completed", "Completed", "Pending"],
})

# Step 1: Use describe(). What is the largest amount?
# Your code here:


# Step 2: Add a column amount_with_vat: amount x 1.07.
# Your code here:


# Step 3: Keep only the "Completed" orders.
# Your code here:


# Step 4: Add a column size: "High" if amount is more than 100, otherwise "Normal".
# Your code here:


# Step 5: For each category, find the total amount, the average amount,
# and the number of orders. Sort by category.
# Your code here:


