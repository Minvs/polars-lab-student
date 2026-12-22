import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# An expression: a calculation (gpa times credits in this example).
# Nothing is calculated yet. It needs a context like select or with_columns.
grade_points = pl.col("gpa") * pl.col("credits")

# select: keep ONLY the columns listed here (name + the new grade_points)
print(students.select("name", grade_points=grade_points))

# with_columns: keep EVERY column, then add grade_points at the end
print(students.with_columns(grade_points=grade_points))

