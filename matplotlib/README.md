# Matplotlib Tutorial

Matplotlib is the most widely used plotting library in Python. It helps you turn numerical or tabular data into charts for exploration, communication, and reporting.

The most common interface is `matplotlib.pyplot`, which is usually imported as `plt`.

## 1. Import Syntax

```python
import matplotlib.pyplot as plt
import numpy as np
```

What this does:

- `matplotlib.pyplot` provides plotting functions like `plot`, `scatter`, and `bar`.
- `as plt` gives it the standard short alias.
- NumPy is commonly used alongside Matplotlib to generate or manipulate data for plots.

## 2. Your First Plot

```python
x = [1, 2, 3, 4]
y = [2, 4, 6, 8]

plt.plot(x, y)
plt.show()
```

What the syntax means:

- `plt.plot(x, y)` draws a line plot.
- `plt.show()` displays the figure window.

Without `show()`, a plain Python script may finish before the chart appears.

## 3. Labels and Title

```python
plt.plot(x, y)
plt.title("Sales Over Time")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()
```

These functions make the chart understandable:

- `title(...)` adds a chart title.
- `xlabel(...)` labels the horizontal axis.
- `ylabel(...)` labels the vertical axis.

## 4. Styling a Line Plot

```python
plt.plot(x, y, color="teal", linestyle="--", marker="o", linewidth=2)
plt.show()
```

What these arguments do:

- `color="teal"` changes the line color.
- `linestyle="--"` uses a dashed line.
- `marker="o"` draws circular markers at each point.
- `linewidth=2` makes the line thicker.

## 5. Figure Size

```python
plt.figure(figsize=(8, 4))
plt.plot(x, y)
plt.show()
```

What this does:

- `figure(...)` creates a new figure.
- `figsize=(8, 4)` sets width and height in inches.

## 6. Scatter Plots

```python
hours = [1, 2, 3, 4, 5]
scores = [55, 62, 70, 78, 90]

plt.scatter(hours, scores, color="darkorange")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.show()
```

Use scatter plots to show relationships between two numeric variables.

## 7. Bar Charts

```python
categories = ["A", "B", "C"]
values = [120, 90, 150]

plt.bar(categories, values, color="steelblue")
plt.show()
```

Bar charts are good for comparing categories.

## 8. Histograms

```python
data = [65, 70, 72, 75, 78, 80, 85, 90, 92]
plt.hist(data, bins=5, color="slategray", edgecolor="black")
plt.show()
```

What this shows:

- Histograms display the distribution of numeric data.
- `bins=5` controls how many intervals the data is grouped into.

## 9. Subplots

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(x, y)
axes[0].set_title("Line Plot")

axes[1].bar(categories, values)
axes[1].set_title("Bar Chart")

plt.tight_layout()
plt.show()
```

Important syntax:

- `plt.subplots(...)` creates a figure and one or more axes.
- `fig` is the full figure.
- `axes` are the individual plotting areas.
- `tight_layout()` reduces overlap between labels and charts.

This object-oriented style is important for more advanced plotting.

## 10. Legends

```python
plt.plot([1, 2, 3], [2, 4, 6], label="Dataset A")
plt.plot([1, 2, 3], [1, 3, 5], label="Dataset B")
plt.legend()
plt.show()
```

`label=...` names a plotted series, and `legend()` displays those names.

## 11. Grids and Annotations

```python
plt.plot(x, y)
plt.grid(True, linestyle=":")
plt.annotate("Peak", xy=(4, 8), xytext=(3, 7))
plt.show()
```

What this does:

- `grid(True)` turns grid lines on.
- `annotate(...)` adds explanatory text pointing to a location.

## 12. Saving Figures

```python
plt.plot(x, y)
plt.savefig("line_chart.png", dpi=300, bbox_inches="tight")
```

What the arguments mean:

- `dpi=300` increases output quality.
- `bbox_inches="tight"` trims unnecessary whitespace.

This is useful for reports, presentations, or documentation.

## 13. Advanced Topics

### Object-Oriented Matplotlib

```python
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y, color="purple")
ax.set_title("Object-Oriented Plot")
ax.set_xlabel("X")
ax.set_ylabel("Y")
plt.show()
```

Why use this approach:

- It is clearer for complex figures.
- It is better for multiple subplots.
- It gives more control than only calling `plt.*`.

### Multiple Plot Types Together

```python
fig, ax = plt.subplots()
ax.bar(categories, values, alpha=0.6, label="Bars")
ax.plot(categories, values, color="black", marker="o", label="Trend")
ax.legend()
plt.show()
```

This is useful when you want to compare exact values and overall trend in the same chart.

### Custom Ticks

```python
plt.xticks(rotation=45)
plt.yticks([0, 50, 100, 150])
```

This helps when category names are long or when you want specific scale markers.

### Colormaps

```python
values = np.random.rand(50)
plt.scatter(np.random.rand(50), np.random.rand(50), c=values, cmap="viridis")
plt.colorbar()
plt.show()
```

What this does:

- `c=values` maps numeric values to colors.
- `cmap="viridis"` chooses the color palette.
- `colorbar()` shows the mapping from value to color.

## 14. Common Matplotlib Functions to Know

- `plt.figure`
- `plt.plot`
- `plt.scatter`
- `plt.bar`
- `plt.hist`
- `plt.subplots`
- `plt.title`
- `plt.xlabel`
- `plt.ylabel`
- `plt.legend`
- `plt.grid`
- `plt.annotate`
- `plt.savefig`
- `plt.show`

## 15. When Matplotlib Is Usually Used

Use Matplotlib when you need:

- quick exploratory plots
- publication-style charts
- subplot dashboards
- chart exports for reports
- custom low-level control over visualizations

See [examples.py](./examples.py) for a runnable example file.
