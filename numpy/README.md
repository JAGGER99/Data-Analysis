# NumPy Tutorial

NumPy is the foundation of scientific computing in Python. It gives you the `ndarray`, which is a fast, memory-efficient array object for working with numbers in one or more dimensions.

## 1. Import Syntax

```python
import numpy as np
```

What this does:

- `import numpy` loads the library.
- `as np` creates a short alias so you can write `np.array(...)` instead of `numpy.array(...)`.

This alias is a community standard, so you will see it in almost every data science project.

## 2. Creating Arrays

```python
numbers = np.array([1, 2, 3, 4])
matrix = np.array([[1, 2], [3, 4]])
zeros = np.zeros((2, 3))
ones = np.ones((3, 2))
range_values = np.arange(0, 10, 2)
evenly_spaced = np.linspace(0, 1, 5)
```

What the syntax means:

- `np.array([...])` converts a Python list into a NumPy array.
- `np.zeros((2, 3))` creates a 2 by 3 array filled with `0`.
- `np.ones((3, 2))` creates a 3 by 2 array filled with `1`.
- `np.arange(start, stop, step)` works like `range`, but returns an array.
- `np.linspace(start, stop, num)` returns `num` evenly spaced values.

## 3. Core Array Concepts

```python
arr = np.array([[10, 20, 30], [40, 50, 60]])

arr.shape
arr.ndim
arr.size
arr.dtype
```

What these attributes do:

- `shape` gives the size of each dimension.
- `ndim` gives the number of dimensions.
- `size` gives the total number of elements.
- `dtype` tells you the data type, such as `int64` or `float64`.

These are some of the most common things to inspect when debugging arrays.

## 4. Indexing and Slicing

```python
arr[0, 1]
arr[1]
arr[:, 0]
arr[0:2, 1:3]
```

How this syntax works:

- `arr[0, 1]` means row `0`, column `1`.
- `arr[1]` gets the second row.
- `arr[:, 0]` gets all rows from the first column.
- `arr[0:2, 1:3]` slices rows `0` through `1` and columns `1` through `2`.

The colon `:` means "take everything in this axis."

## 5. Reshaping Arrays

```python
values = np.arange(12)
grid = values.reshape(3, 4)
flat = grid.ravel()
transposed = grid.T
```

What this does:

- `reshape(3, 4)` changes the array into 3 rows and 4 columns.
- `ravel()` flattens the array into one dimension.
- `.T` transposes rows and columns.

Reshaping is extremely common when preparing data for analysis or machine learning.

## 6. Vectorized Operations

```python
arr = np.array([1, 2, 3])

arr + 10
arr * 2
arr ** 2
```

Why this matters:

- NumPy applies operations element by element.
- `arr + 10` adds `10` to every element.
- `arr * 2` multiplies every element by `2`.
- `arr ** 2` squares every element.

This is called vectorization. It is faster and cleaner than writing manual loops.

## 7. Broadcasting

```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])
offsets = np.array([10, 20, 30])

matrix + offsets
```

Broadcasting lets NumPy combine arrays with compatible shapes without you manually repeating values.

In this example:

- `matrix` has shape `(2, 3)`
- `offsets` has shape `(3,)`

NumPy treats `offsets` as if it were copied across each row.

## 8. Useful Mathematical Functions

```python
data = np.array([5, 10, 15, 20])

np.sum(data)
np.mean(data)
np.median(data)
np.std(data)
np.min(data)
np.max(data)
```

These functions are used constantly in descriptive statistics and preprocessing.

Axis-based operations are also important:

```python
matrix = np.array([[1, 2], [3, 4]])

np.sum(matrix, axis=0)
np.sum(matrix, axis=1)
```

What `axis` means:

- `axis=0` works down rows, so you get one result per column.
- `axis=1` works across columns, so you get one result per row.

## 9. Boolean Masks and Filtering

```python
scores = np.array([55, 72, 91, 48, 88])
high_scores = scores[scores >= 70]
```

How this syntax works:

- `scores >= 70` creates an array of `True` and `False` values.
- `scores[...]` uses that boolean mask to keep only matching elements.

This is one of the most useful patterns in data cleaning.

## 10. Combining and Splitting Arrays

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

np.concatenate([a, b])
np.stack([a, b])
```

Difference:

- `concatenate` joins arrays along an existing axis.
- `stack` creates a new axis.

For 2D arrays, you will also often use:

```python
np.vstack([a, b])
np.hstack([a, b])
```

## 11. Random Numbers

```python
rng = np.random.default_rng(42)

rng.integers(0, 10, size=5)
rng.random(3)
rng.normal(loc=0, scale=1, size=4)
```

Why use this syntax:

- `default_rng(42)` creates a random number generator with a fixed seed.
- A seed makes results reproducible, which is important in analysis and machine learning.

## 12. Advanced Topics

### Views vs Copies

```python
arr = np.array([1, 2, 3, 4])
slice_view = arr[1:3]
slice_view[0] = 999
```

Important idea:

- Many slices return a view, not a full copy.
- Changing the view may change the original array.

If you need a separate array:

```python
safe_copy = arr[1:3].copy()
```

### Linear Algebra

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

A @ B
np.linalg.det(A)
np.linalg.inv(A)
np.linalg.eig(A)
```

What this syntax does:

- `@` performs matrix multiplication.
- `np.linalg` contains linear algebra tools used in advanced analytics, optimization, and ML.

### Conditional Logic

```python
values = np.array([5, 10, 15, 20])
labels = np.where(values >= 10, "high", "low")
```

`np.where(condition, x, y)` returns `x` where the condition is true, otherwise `y`.

## 13. Common NumPy Functions to Know

- `np.array`
- `np.arange`
- `np.linspace`
- `np.zeros`
- `np.ones`
- `np.reshape`
- `np.sum`
- `np.mean`
- `np.std`
- `np.where`
- `np.concatenate`
- `np.stack`
- `np.random.default_rng`
- `np.linalg.inv`

## 14. When NumPy Is Usually Used

Use NumPy when you need:

- fast numerical computations
- matrix and vector operations
- statistical calculations
- preprocessing before pandas or scikit-learn
- efficient handling of large arrays

## 15. Practice Ideas

1. Create a 4 by 4 array and compute row sums and column sums.
2. Filter out values smaller than the mean.
3. Generate random data and standardize it with `(x - mean) / std`.
4. Multiply two matrices using `@`.

See [examples.py](./examples.py) for a runnable walkthrough.
