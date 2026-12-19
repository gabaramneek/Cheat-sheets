"""
Seaborn (Statistical Data Visualization) - Comprehensive Cheat Sheet
Organized by Component: Theme & Styling Setup, Relational Plots (scatter/line),
Distribution Plots (hist/kde/ecdf), Categorical Plots (box/violin/bar/strip),
Regression Plots (regplot/lmplot/residplot), Matrix Plots (heatmap/clustermap),
Multi-Plot Grids (FacetGrid/pairplot/jointplot), Axes-Level vs Figure-Level,
and Saving Figures.

Each section includes its own `import` statements directly inside so you can
copy-paste any block into your project independently.

Note: `plt.show()` calls are commented out so the script runs cleanly in any
terminal without blocking on pop-up GUI windows.
"""

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for headless execution / saving files

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Create a small reusable sample DataFrame (no internet download needed)
rng = np.random.default_rng(42)
n = 120
df = pd.DataFrame({
    "time_hr": np.tile(np.arange(1, 31), 4),
    "asset": np.repeat(["Pump A", "Pump B", "Pump C", "Pump D"], 30),
    "shift": rng.choice(["Day", "Night"], size=n),
    "temperature_c": rng.normal(72, 8, size=n),
    "vibration_mm_s": rng.normal(3.2, 0.9, size=n),
    "pressure_bar": rng.normal(12.0, 1.5, size=n),
})
df["vibration_mm_s"] = df["vibration_mm_s"] + 0.06 * (df["temperature_c"] - 72)


# =============================================================================
# 1. THEME, CONTEXT & COLOR PALETTES
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

# Set global look: style ("whitegrid", "darkgrid", "white", "dark", "ticks")
# and context scaling ("paper", "notebook", "talk", "poster")
sns.set_theme(style="whitegrid", context="notebook", palette="deep")

# Useful color palettes:
# - Categorical: "deep", "muted", "pastel", "Set2", "colorblind"
# - Sequential:  "viridis", "mako", "rocket", "Blues"
# - Diverging:   "coolwarm", "vlag", "RdBu_r"
# sns.set_palette("colorblind")


# =============================================================================
# 2. RELATIONAL PLOTS (Scatter & Line)
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

# Axes-level scatter plot with hue, style, and size encoding
fig, ax = plt.subplots(figsize=(7, 4.5))
sns.scatterplot(
    data=df,
    x="temperature_c",
    y="vibration_mm_s",
    hue="asset",             # Color by category
    style="shift",           # Marker shape by category
    size="pressure_bar",     # Marker size by numeric value
    alpha=0.8,
    ax=ax,
)
ax.set_title("Temperature vs Vibration by Asset & Shift")
plt.close(fig)

# Axes-level line plot (automatically plots mean + 95% CI band for repeated x)
fig, ax = plt.subplots(figsize=(7, 4))
sns.lineplot(
    data=df,
    x="time_hr",
    y="temperature_c",
    hue="shift",
    errorbar="sd",           # "ci" (default 95%), "sd", or None
    ax=ax,
)
ax.set_title("Temperature Trend Over Time")
plt.close(fig)

# Figure-level relational wrapper (supports faceting via col/row)
g = sns.relplot(
    data=df,
    x="temperature_c",
    y="vibration_mm_s",
    hue="shift",
    col="asset",
    col_wrap=2,
    kind="scatter",          # "scatter" or "line"
    height=3,
)
plt.close(g.fig)


# =============================================================================
# 3. DISTRIBUTION PLOTS (Histogram, KDE, ECDF)
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

# Histogram + KDE curve overlay
fig, ax = plt.subplots(figsize=(7, 4))
sns.histplot(
    data=df,
    x="temperature_c",
    hue="shift",
    kde=True,                # Overlay smooth Kernel Density Estimate
    stat="density",          # "count", "frequency", "probability", "density"
    bins=20,
    alpha=0.45,
    ax=ax,
)
ax.set_title("Bearing Temperature Distribution")
plt.close(fig)

# Pure KDE plot (filled)
fig, ax = plt.subplots(figsize=(7, 4))
sns.kdeplot(data=df, x="vibration_mm_s", hue="shift", fill=True, alpha=0.35, ax=ax)
ax.set_title("Vibration Density by Shift")
plt.close(fig)

# ECDF (Empirical Cumulative Distribution Function — no bin tuning needed)
fig, ax = plt.subplots(figsize=(7, 4))
sns.ecdfplot(data=df, x="temperature_c", hue="shift", ax=ax)
ax.set_title("ECDF of Bearing Temperature")
plt.close(fig)


# =============================================================================
# 4. CATEGORICAL PLOTS (Box, Violin, Bar, Count, Strip)
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

# Box plot + overlaid strip plot (shows both quartiles and individual points)
fig, ax = plt.subplots(figsize=(7.5, 4.5))
sns.boxplot(data=df, x="asset", y="temperature_c", hue="shift", ax=ax)
sns.stripplot(data=df, x="asset", y="temperature_c", color="black", size=2.5, alpha=0.35, ax=ax)
ax.set_title("Temperature Spread by Asset")
plt.close(fig)

# Violin plot (split=True compares 2 hue levels side-by-side in one violin)
fig, ax = plt.subplots(figsize=(7.5, 4.5))
sns.violinplot(data=df, x="asset", y="vibration_mm_s", hue="shift", split=True, inner="quart", ax=ax)
ax.set_title("Vibration Distribution (Split Violin)")
plt.close(fig)

# Bar plot (shows mean + error bar) and Count plot (frequency of categories)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
sns.barplot(data=df, x="asset", y="temperature_c", errorbar="sd", ax=ax1)
ax1.set_title("Mean Temperature (± SD)")
sns.countplot(data=df, x="asset", hue="shift", ax=ax2)
ax2.set_title("Observation Count")
fig.tight_layout()
plt.close(fig)


# =============================================================================
# 5. REGRESSION PLOTS (regplot, lmplot, residplot)
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

# Axes-level linear regression with 95% confidence interval
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
sns.regplot(data=df, x="temperature_c", y="vibration_mm_s", scatter_kws={"alpha": 0.5}, ax=ax1)
ax1.set_title("Linear Fit (regplot)")

# Residual plot (check for non-linearity / heteroscedasticity)
sns.residplot(data=df, x="temperature_c", y="vibration_mm_s", lowess=False, ax=ax2)
ax2.set_title("Residuals (residplot)")
fig.tight_layout()
plt.close(fig)

# Figure-level regression split by category
g = sns.lmplot(data=df, x="temperature_c", y="vibration_mm_s", hue="shift", height=4, aspect=1.2)
plt.close(g.fig)


# =============================================================================
# 6. MATRIX PLOTS (Correlation Heatmap & Clustermap)
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

corr = df[["temperature_c", "vibration_mm_s", "pressure_bar", "time_hr"]].corr()

# Annotated correlation heatmap (mask upper triangle for cleaner look)
mask = np.triu(np.ones_like(corr, dtype=bool))
fig, ax = plt.subplots(figsize=(6, 4.8))
sns.heatmap(
    corr,
    mask=mask,
    annot=True,              # Display numeric correlation values
    fmt=".2f",
    cmap="coolwarm",
    center=0,                # Anchor white/neutral color at 0
    vmin=-1,
    vmax=1,
    linewidths=0.5,
    square=True,
    ax=ax,
)
ax.set_title("Feature Correlation Matrix")
plt.close(fig)


# =============================================================================
# 7. MULTI-PLOT GRIDS (Pairplot, Jointplot, FacetGrid)
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

# Pairplot: pairwise scatter + diagonal distributions across numeric columns
pg = sns.pairplot(
    data=df[["temperature_c", "vibration_mm_s", "pressure_bar", "shift"]],
    hue="shift",
    corner=True,             # Plot only lower triangle (less redundant)
    diag_kind="kde",         # "hist" or "kde"
)
plt.close(pg.fig)

# Jointplot: bivariate relationship + marginal distributions on top/right
jg = sns.jointplot(
    data=df,
    x="temperature_c",
    y="vibration_mm_s",
    hue="shift",
    kind="scatter",          # "scatter", "kde", "hist", "hex", "reg"
)
plt.close(jg.fig)


# =============================================================================
# 8. SAVING HIGH-RESOLUTION FIGURES & CLEANUP
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

# For Axes-level plots (scatterplot, histplot, boxplot, heatmap, etc.):
# fig.savefig("plot.png", dpi=300, bbox_inches="tight")

# For Figure-level plots (relplot, displot, catplot, lmplot, pairplot, jointplot):
# g.savefig("grid_plot.png", dpi=300, bbox_inches="tight")

# Clean minimalist look (remove top and right spines):
# sns.despine()


if __name__ == "__main__":
    print(f"Seaborn cheat sheet executed successfully! (Seaborn {sns.__version__})")
