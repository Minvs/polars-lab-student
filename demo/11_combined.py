import polars as pl

students = pl.DataFrame({
    "name":    ["Guide", "Indy", "Sun", "Ryu", "Theo", "Aki"],
    "faculty": ["CS", "CS", "KDAI", "KDAI", "KDAI", "KDAI"],
    "year":    [59, 67, 68, 68, 68, 68],
    "gpa":     [3.98, 3.41, 3.12, 2.87, 3.65, 3.29],
    "credits": [21, 18, 22, 19, 21, 20],
})

# Do Honors students earn more grade points than the rest?
result = (
    students
    .filter(pl.col("credits") >= 19)     # 5 rows left (Indy is out)
    .with_columns(                       # 2 new columns
        grade_points=pl.col("gpa") * pl.col("credits"),
        honors=pl.when(pl.col("gpa") >= 3.5)
        .then(pl.lit("Honors"))          # Guide, Theo
        .otherwise(pl.lit("-")),         # Sun, Ryu, Aki
    )
    .group_by("honors")                  # 2 groups
    .agg(
        students=pl.len(),
        avg_points=pl.col("grade_points").mean(),
    )
    .sort("honors")
)
print(result)
