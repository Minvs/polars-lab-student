import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})
students.write_csv("students.csv")  # the file both versions read

# Eager: every line runs right away
df = pl.read_csv("students.csv")
high_gpa = df.filter(pl.col("gpa") > 3.0)
print(high_gpa)                     # a real table (in-between result)

eager_result = (
    high_gpa.group_by("faculty")
    .agg(total_credits=pl.col("credits").sum())
    .sort("faculty")
)
print(eager_result)

# Lazy: nothing runs until .collect()
query = (
    pl.scan_csv("students.csv")
    .filter(pl.col("gpa") > 3.0)
    .group_by("faculty")
    .agg(total_credits=pl.col("credits").sum())
    .sort("faculty")
)
print(query)                        # a plan, not data

lazy_result = query.collect()       # runs the whole plan now
print(lazy_result)

print(eager_result.equals(lazy_result))  # True: same answer

