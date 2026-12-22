import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# filter: keep only the rows where EVERY condition is true.
# Each condition is an expression that gives True or False for each row.
# Commas between conditions mean "and".
result = students.filter(
    pl.col("faculty") == "KDAI",  # only KDAI students
    pl.col("gpa") > 3.0,          # and only GPA above 3.0
)
print(result)

