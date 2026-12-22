import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# Each aggregation turns a whole group into ONE value.
# Write it after a column: pl.col("gpa").sum(). pl.len() needs no column.
result = (
    students.group_by("faculty")
    .agg(
        sum=pl.col("credits").sum(),    # total
        mean=pl.col("credits").mean(),  # average
        min=pl.col("credits").min(),    # smallest
        max=pl.col("credits").max(),    # largest
        len=pl.len(),                   # number of rows
    )
    .sort("faculty")
)
print(result)
