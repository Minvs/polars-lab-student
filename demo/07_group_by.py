import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# group_by: put rows with the same faculty together (CS group, KDAI group).
# agg: calculate one value per group for each expression.
result = (
    students.group_by("faculty")
    .agg(
        avg_gpa=pl.col("gpa").mean(),            # average GPA
        best_gpa=pl.col("gpa").max(),            # highest GPA
        total_credits=pl.col("credits").sum(),   # all credits added up
        students=pl.len(),                       # number of rows in the group
    )
    .sort("faculty")  # group order can change each run, so sort it
)
print(result)

