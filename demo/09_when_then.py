import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# when/then/otherwise: an if/else that runs on every row at once.
# when: the condition, then: value if True, otherwise: value if False.
# Text values need pl.lit(...). A plain "Honors" is read as a column name (error).
result = students.with_columns(
    honors=pl.when(pl.col("gpa") >= 3.5)  # if GPA is 3.5 or more
    .then(pl.lit("Honors"))               # write "Honors"
    .otherwise(pl.lit("-")),              # else write "-"
)
print(result)

