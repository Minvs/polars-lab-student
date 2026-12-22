import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})
students.write_csv("students.csv")

# The same lazy query from the eager vs lazy example
query = (
    pl.scan_csv("students.csv")
    .filter(pl.col("gpa") > 3.0)
    .group_by("faculty")
    .agg(total_credits=pl.col("credits").sum())
    .sort("faculty")
)

# Plans read from the BOTTOM up (the first step is at the bottom).
print(query.explain(optimized=False))  # the plan as you wrote it
print()
print(query.explain())                 # the plan Polars will actually run
