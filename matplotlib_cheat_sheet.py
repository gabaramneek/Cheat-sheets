"""
Matplotlib (Data Visualization) - Comprehensive Cheat Sheet
Organized by Component: Figure/Axes Setup, Line & Scatter Plots, Bar & Histogram
Plots, Box/Violin & Distribution Plots, Heatmaps & Images (imshow), Subplots &
Layouts, Styling/Annotations/Legends, Twin Axes & Error Bars, and Saving Figures.

Each section includes its own `import` statements directly inside so you can
copy-paste any block into your project independently.

Note: `plt.show()` calls are commented out so the script runs cleanly in any
terminal without blocking on pop-up GUI windows.
"""

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for headless execution / saving files

import numpy as np
import matplotlib.pyplot as plt


# =============================================================================
# 1. BASIC FIGURE & AXES SETUP (Recommended Object-Oriented API)
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.sin(x)

fig, ax = plt.subplots(figsize=(8, 4.5), dpi=100)     # Always prefer OO API (fig, ax)
ax.plot(x, y, label="sin(x)", color="steelblue", linewidth=2)
ax.set_title("Basic Line Plot", fontsize=14, fontweight="bold")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Amplitude")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend(loc="upper right")
fig.tight_layout()                                    # Prevents clipped labels
# plt.show()
plt.close(fig)


# =============================================================================
# 2. LINE, SCATTER & MULTI-SERIES PLOTS
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 50)
rng = np.random.default_rng(42)

# Multiple lines with distinct styles & markers
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(x, np.sin(x), "-", color="#1f77b4", lw=2, label="Solid")
ax.plot(x, np.cos(x), "--", color="#ff7f0e", lw=2, label="Dashed")
ax.plot(x[::3], np.sin(x[::3]) * 0.5, "o:", color="#2ca02c", markersize=5, label="Dotted + Markers")
ax.axhline(0, color="black", lw=0.8, alpha=0.6)       # Horizontal reference line
ax.axvline(5, color="red", ls=":", lw=1.0, alpha=0.7) # Vertical reference line
ax.fill_between(x, np.sin(x) - 0.2, np.sin(x) + 0.2, alpha=0.15)  # Shaded confidence band
ax.legend()
plt.close(fig)

# Scatter plot with color & size encoding (4D visualization)
sx = rng.normal(size=100)
sy = sx * 1.5 + rng.normal(scale=0.8, size=100)
colors = rng.uniform(0, 1, size=100)
sizes = rng.uniform(20, 200, size=100)

fig, ax = plt.subplots(figsize=(6, 5))
sc = ax.scatter(sx, sy, c=colors, s=sizes, cmap="viridis", alpha=0.75, edgecolors="k", linewidths=0.4)
fig.colorbar(sc, ax=ax, label="Color Value")
ax.set_title("Scatter Plot with Colorbar")
plt.close(fig)


# =============================================================================
# 3. BAR CHARTS & HISTOGRAMS
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

categories = ["Pump A", "Pump B", "Pump C", "Pump D"]
values = [42, 68, 55, 81]

# Vertical bar chart with value labels
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(categories, values, color="#3b82f6", width=0.55)
ax.bar_label(bars, padding=3, fmt="%d")               # Direct data labels on bars
ax.set_ylim(0, 95)
ax.set_title("Downtime Hours by Asset")
plt.close(fig)

# Horizontal bar chart (great for long category names / feature importances)
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(categories, values, color="#10b981")
ax.invert_yaxis()                                     # Top-to-bottom ordering
plt.close(fig)

# Histogram with density overlay
samples = np.random.default_rng(0).normal(loc=70, scale=8, size=500)
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(samples, bins=25, density=True, color="#6366f1", alpha=0.65, edgecolor="white")
ax.set_title("Bearing Temperature Distribution (°C)")
plt.close(fig)


# =============================================================================
# 4. BOX PLOTS, VIOLIN PLOTS & ERROR BARS
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
groups = [rng.normal(70, 5, 100), rng.normal(75, 8, 100), rng.normal(68, 3, 100)]

# Box plot & Violin plot side-by-side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.boxplot(groups, labels=["Shift 1", "Shift 2", "Shift 3"], patch_artist=True)
ax1.set_title("Box Plot")
ax2.violinplot(groups, showmeans=True, showmedians=True)
ax2.set_xticks([1, 2, 3], labels=["Shift 1", "Shift 2", "Shift 3"])
ax2.set_title("Violin Plot")
plt.close(fig)

# Error bars
ex = np.arange(5)
ey = np.array([10, 14, 12, 18, 16])
err = np.array([1.2, 1.5, 0.9, 2.0, 1.1])
fig, ax = plt.subplots(figsize=(6, 4))
ax.errorbar(ex, ey, yerr=err, fmt="-o", capsize=4, color="#ef4444", ecolor="gray")
ax.set_title("Mean with Error Bars")
plt.close(fig)


# =============================================================================
# 5. HEATMAPS, IMAGES (`imshow`) & CONTOUR PLOTS
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

mat = np.random.default_rng(1).uniform(0, 1, size=(5, 5))

fig, ax = plt.subplots(figsize=(5.5, 4.5))
im = ax.imshow(mat, cmap="coolwarm", aspect="auto", vmin=0, vmax=1)
fig.colorbar(im, ax=ax)

# Annotate each cell with its numeric value
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        ax.text(j, i, f"{mat[i, j]:.2f}", ha="center", va="center", color="black", fontsize=9)
ax.set_title("Annotated Heatmap")
plt.close(fig)


# =============================================================================
# 6. SUBPLOTS, GRID LAYOUTS & TWIN AXES
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 50)

# 2x2 grid with shared x-axis
fig, axes = plt.subplots(2, 2, figsize=(9, 6), sharex=True, constrained_layout=True)
axes[0, 0].plot(x, np.sin(x));       axes[0, 0].set_title("sin(x)")
axes[0, 1].plot(x, np.cos(x));       axes[0, 1].set_title("cos(x)")
axes[1, 0].plot(x, x ** 2);          axes[1, 0].set_title("x^2")
axes[1, 1].plot(x, np.sqrt(x));      axes[1, 1].set_title("sqrt(x)")
fig.suptitle("2x2 Subplot Grid", fontsize=14)
plt.close(fig)

# Dual y-axes (twinx) for two different units/scales
fig, ax1 = plt.subplots(figsize=(7, 4))
ax1.plot(x, np.exp(x / 5), color="tab:blue", label="Temp (°C)")
ax1.set_ylabel("Temp (°C)", color="tab:blue")

ax2 = ax1.twinx()
ax2.plot(x, np.sin(x) + 2, color="tab:orange", ls="--", label="Vibration (mm/s)")
ax2.set_ylabel("Vibration (mm/s)", color="tab:orange")
plt.close(fig)


# =============================================================================
# 7. ANNOTATIONS, TEXT, LOG SCALES & SPINE STYLING
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.sin(x)

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y)

# Point out a specific feature with an arrow annotation
peak_x = np.pi / 2
ax.annotate(
    "Global Peak",
    xy=(peak_x, 1.0),
    xytext=(peak_x + 1.5, 0.75),
    arrowprops=dict(arrowstyle="->", color="black", lw=1.2),
    fontsize=10,
)

# Clean minimalist look: hide top and right borders (spines)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Scale & tick customization helpers
# ax.set_xscale("log")                                # Log scale on x-axis
# ax.set_yscale("log")                                # Log scale on y-axis
# ax.set_xticks([0, np.pi, 2*np.pi, 3*np.pi], ["0", "π", "2π", "3π"])
# ax.tick_params(axis="x", rotation=45)               # Rotate crowded labels
plt.close(fig)


# =============================================================================
# 8. STYLES & SAVING HIGH-RESOLUTION FIGURES
# =============================================================================
import matplotlib.pyplot as plt

# Built-in themes (list all via plt.style.available)
# plt.style.use("seaborn-v0_8-whitegrid")
# plt.style.use("ggplot")
# plt.style.use("dark_background")

# Reset back to default style
# plt.style.use("default")

# Save figure cleanly (always call BEFORE plt.show())
# fig.savefig(
#     "my_plot.png",          # Also supports .pdf, .svg, .jpg
#     dpi=300,                # High resolution for reports / publications
#     bbox_inches="tight",    # Trim extra whitespace around edges
#     transparent=False,      # Set True for transparent background
# )


if __name__ == "__main__":
    print(f"Matplotlib cheat sheet executed successfully! (Matplotlib {matplotlib.__version__})")
