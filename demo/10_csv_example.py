import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# write_csv: save the table as a CSV file (in the folder you run this from)
students.write_csv("students.csv")

# read_csv: read the file back into a new DataFrame.
# Polars guesses each column's type (str, i64, f64) from the data.
loaded = pl.read_csv("students.csv")
print(loaded.head(3))  # show the first 3 rows

