import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# Math: gives a new column of numbers        # Guide's row (credits = 21)
print(students.select(
    "name",
    plus=pl.col("credits") + 3,              # 24
    minus=pl.col("credits") - 3,             # 18
    times=pl.col("gpa") * pl.col("credits"), # 83.58 (column * column)
    divide=pl.col("credits") / 3,            # 7.0   (always a decimal)
    power=pl.col("credits") ** 2,            # 441
    remainder=pl.col("credits") % 2,         # 1     (21 is odd)
))

# Compare: gives a new column of true/false  # Guide's row (gpa = 3.98)
print(students.select(
    "name",
    equal=pl.col("faculty") == "KDAI",       # false
    not_equal=pl.col("faculty") != "KDAI",   # true
    more=pl.col("gpa") > 3.5,                # true
    at_least=pl.col("gpa") >= 3.98,          # true
    less=pl.col("credits") < 20,             # false
    at_most=pl.col("credits") <= 21,         # true
))
