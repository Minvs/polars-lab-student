import polars as pl

orders = pl.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer": ["Indy", "Guide", "Sun", "Ryu", "Theo", "Guide", "Indy", "Aki"],
    "category": ["Books", "Games", "Books", "Snacks", "Games", "Snacks", "Games", "Books"],
    "amount":   [50.0, 120.0, 300.0, 80.0, 150.0, 20.0, 95.0, 210.0],
    "status":   ["Completed", "Pending", "Completed", "Refunded", "Completed", "Completed", "Completed", "Pending"],
})

print(orders)
