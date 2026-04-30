import numpy as np
import matplotlib.pyplot as plt


x = np.arange(1, 6)
y = np.array([2, 5, 3, 7, 6])

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].plot(x, y, color="teal", marker="o")
axes[0, 0].set_title("Line Plot")
axes[0, 0].set_xlabel("X")
axes[0, 0].set_ylabel("Y")
axes[0, 0].grid(True, linestyle=":")

axes[0, 1].bar(["A", "B", "C", "D"], [4, 7, 3, 6], color="steelblue")
axes[0, 1].set_title("Bar Chart")

axes[1, 0].scatter([1, 2, 3, 4, 5], [55, 65, 70, 82, 90], color="darkorange")
axes[1, 0].set_title("Scatter Plot")
axes[1, 0].set_xlabel("Hours Studied")
axes[1, 0].set_ylabel("Score")

rng = np.random.default_rng(42)
axes[1, 1].hist(rng.normal(loc=75, scale=8, size=100), bins=10, color="slategray", edgecolor="black")
axes[1, 1].set_title("Histogram")

plt.tight_layout()
plt.show()
