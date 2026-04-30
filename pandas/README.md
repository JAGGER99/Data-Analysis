# Pandas Tutorial

Pandas is the main Python library for working with tabular data. It is built on top of NumPy and provides high-level tools for cleaning, exploring, reshaping, and aggregating data.

The two core objects are:

- `Series`: a one-dimensional labeled array
- `DataFrame`: a two-dimensional table with rows and columns

## 1. Import Syntax

```python
import pandas as pd
```

What this does:

- `import pandas` loads the library.
- `as pd` gives it a short standard alias.

## 2. Creating a Series and DataFrame

```python
import pandas as pd

scores = pd.Series([88, 92, 79], name="score")

students = pd.DataFrame(
    {
        "name": ["Ana", "Ben", "Cara"],
        "score": [88, 92, 79],
        "passed": [True, True, True],
    }
)
```

What this syntax does:

- `pd.Series(...)` creates a labeled one-dimensional structure.
- `pd.DataFrame({...})` creates a table from a dictionary where keys become column names.

## 3. Inspecting Data

```python
students.head()
students.tail()
students.info()
students.describe()
students.shape
students.columns
students.index
```

Most common uses:

- `head()` shows the first rows.
- `tail()` shows the last rows.
- `info()` shows column types and missing values.
- `describe()` gives summary statistics for numeric columns.
- `shape` returns `(rows, columns)`.

## 4. Selecting Data

```python
students["name"]
students[["name", "score"]]
students.loc[0, "score"]
students.iloc[0, 1]
```

What the syntax means:

- `students["name"]` selects one column.
- `students[["name", "score"]]` selects multiple columns.
- `loc` selects by label.
- `iloc` selects by integer position.

This difference becomes important once your index is not just `0, 1, 2, ...`.

## 5. Filtering Rows

```python
high_scores = students[students["score"] >= 90]
```

How this works:

- `students["score"] >= 90` creates a boolean Series.
- `students[...]` uses that Series to keep only matching rows.

For multiple conditions:

```python
students[(students["score"] >= 80) & (students["passed"] == True)]
```

Notes:

- Use `&` for "and"
- Use `|` for "or"
- Wrap each condition in parentheses

## 6. Adding and Modifying Columns

```python
students["grade_bonus"] = 5
students["final_score"] = students["score"] + students["grade_bonus"]
students["status"] = students["score"].apply(lambda value: "excellent" if value >= 90 else "good")
```

What this syntax does:

- Assigning to `students["new_column"]` creates or replaces a column.
- Operations between columns are vectorized.
- `apply(...)` runs a function on each value in a Series.

## 7. Missing Data

```python
students.isna()
students.isna().sum()
students.dropna()
students.fillna(0)
students["score"].fillna(students["score"].mean())
```

Why this matters:

- Missing values are common in real datasets.
- `isna()` checks which values are missing.
- `dropna()` removes missing rows or columns.
- `fillna(...)` replaces missing values.

## 8. Sorting and Ranking

```python
students.sort_values("score", ascending=False)
students.sort_index()
students["score"].rank(ascending=False)
```

These are useful for leaderboards, priority ordering, and analysis workflows.

## 9. GroupBy

```python
sales = pd.DataFrame(
    {
        "team": ["A", "A", "B", "B", "C"],
        "region": ["North", "South", "North", "South", "North"],
        "revenue": [100, 120, 90, 140, 130],
    }
)

sales.groupby("team")["revenue"].mean()
sales.groupby(["team", "region"])["revenue"].sum()
```

What `groupby` does:

- It splits the data into groups.
- It applies a calculation to each group.
- It combines the results.

This is one of the most important pandas patterns.

## 10. Aggregation

```python
sales.groupby("team").agg(
    total_revenue=("revenue", "sum"),
    avg_revenue=("revenue", "mean"),
    max_revenue=("revenue", "max"),
)
```

This syntax lets you define multiple output columns and multiple summary functions in one step.

## 11. Working with Dates

```python
df = pd.DataFrame({"date": ["2026-01-01", "2026-01-15", "2026-02-01"]})
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.month
df["day_name"] = df["date"].dt.day_name()
```

Important parts:

- `pd.to_datetime(...)` converts strings into datetime values.
- `.dt` gives access to date-related attributes and methods.

## 12. Reading and Writing Files

```python
df = pd.read_csv("data.csv")
df.to_csv("cleaned_data.csv", index=False)
```

What this syntax does:

- `read_csv(...)` loads a CSV file into a DataFrame.
- `to_csv(..., index=False)` writes a CSV file without saving the index as a separate column.

Other common file functions:

- `pd.read_excel(...)`
- `df.to_excel(...)`
- `pd.read_json(...)`
- `df.to_parquet(...)`

## 13. Merge, Join, and Concatenate

```python
left = pd.DataFrame({"id": [1, 2], "name": ["Ana", "Ben"]})
right = pd.DataFrame({"id": [1, 2], "score": [88, 92]})

merged = left.merge(right, on="id", how="inner")
combined = pd.concat([left, left], ignore_index=True)
```

What these do:

- `merge(...)` combines tables using matching keys.
- `concat(...)` stacks tables together by rows or columns.

`merge` is similar to SQL joins and is essential in real data work.

## 14. Pivoting and Reshaping

```python
pivot_table = sales.pivot_table(
    values="revenue",
    index="team",
    columns="region",
    aggfunc="sum",
)
```

This converts long-format data into a summarized table.

You will also often see:

- `melt(...)` to go from wide format to long format
- `pivot(...)` to reshape without aggregation
- `stack()` and `unstack()` for index-based reshaping

## 15. Advanced Topics

### Method Chaining

```python
result = (
    sales.dropna()
    .assign(revenue_k=lambda df: df["revenue"] / 1000)
    .groupby("team", as_index=False)
    .agg(avg_revenue=("revenue", "mean"))
    .sort_values("avg_revenue", ascending=False)
)
```

Why this is useful:

- It keeps transformations readable.
- It reduces temporary variables.
- It makes analysis pipelines easier to follow.

### Categorical Data

```python
students["level"] = pd.Categorical(
    ["beginner", "advanced", "beginner"],
    categories=["beginner", "intermediate", "advanced"],
    ordered=True,
)
```

Categorical types help with memory usage and ordered labels.

### Window Functions

```python
sales["rolling_mean"] = sales["revenue"].rolling(window=2).mean()
sales["running_total"] = sales["revenue"].cumsum()
```

This is useful for time series and sequential analysis.

## 16. Common Pandas Functions to Know

- `pd.DataFrame`
- `pd.Series`
- `pd.read_csv`
- `head`
- `info`
- `describe`
- `loc`
- `iloc`
- `groupby`
- `agg`
- `merge`
- `concat`
- `pivot_table`
- `fillna`
- `dropna`
- `sort_values`

## 17. When Pandas Is Usually Used

Use pandas when you need:

- table-based data cleaning
- filtering and selecting rows
- grouped summaries
- merging datasets
- time series preparation
- data export for reports or machine learning

See [examples.py](./examples.py) for a runnable guided example.
