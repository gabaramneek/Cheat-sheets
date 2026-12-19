"""
Plotly (Interactive Data Visualization) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Version Check, Plotly Express (Line, Scatter,
Bar, Histogram, Box, Violin, Pie), Correlation Heatmap & Density, Graph Objects
(`go.Figure` for Fine-Grained Control), Subplots (`make_subplots`) & Twin Axes,
Layout / Styling / Annotations / Themes, Faceting & Animation Frames,
3D & Financial Plots (Candlestick), and Exporting (HTML, PNG, JSON).

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Most execution blocks (including `fig.show()` and static image exports)
are commented out so the file passes syntax checks cleanly and stays safe to
keep alongside your projects.
"""

# =============================================================================
# 1. INSTALLATION & VERSION CHECK
# =============================================================================
# Install: pip install -U plotly pandas numpy
# Optional static image export (.png/.pdf/.svg): pip install -U kaleido
# import plotly
# import plotly.express as px
# import plotly.graph_objects as go
# print("Plotly version:", plotly.__version__)


# =============================================================================
# 2. PLOTLY EXPRESS: LINE, SCATTER & MULTI-SERIES PLOTS
# =============================================================================
# import numpy as np
# import pandas as pd
# import plotly.express as px

# rng = np.random.default_rng(42)
# df = pd.DataFrame({
#     "time_hr": np.tile(np.arange(1, 31), 2),
#     "asset": np.repeat(["Pump A", "Pump B"], 30),
#     "temp_c": rng.normal(72, 6, 60),
#     "vibration": rng.normal(3.2, 0.8, 60),
#     "pressure": rng.normal(12.0, 1.5, 60),
# })

# Interactive scatter plot with hover tooltips, color, size & symbol
# fig = px.scatter(
#     df,
#     x="temp_c",
#     y="vibration",
#     color="asset",
#     size="pressure",
#     symbol="asset",
#     hover_data=["time_hr", "pressure"],
#     trendline="ols",                    # Optional linear fit (requires statsmodels)
#     title="Temperature vs Vibration (Interactive)",
# )
# fig.show()

# Interactive line plot
# fig = px.line(
#     df,
#     x="time_hr",
#     y="temp_c",
#     color="asset",
#     markers=True,
#     title="Bearing Temperature Over Time",
# )
# fig.show()


# =============================================================================
# 3. BAR, HISTOGRAM, BOX, VIOLIN & PIE CHARTS
# =============================================================================
# import plotly.express as px

# Grouped / stacked bar chart
# fig_bar = px.bar(
#     df.groupby("asset", as_index=False)["vibration"].mean(),
#     x="asset",
#     y="vibration",
#     color="asset",
#     text_auto=".2f",                    # Direct data labels on bars
#     title="Mean Vibration by Asset",
# )
# fig_bar.show()

# Histogram with marginal box plot
# fig_hist = px.histogram(
#     df,
#     x="temp_c",
#     color="asset",
#     nbins=20,
#     barmode="overlay",                  # "overlay", "group", or "stack"
#     marginal="box",                     # Adds mini boxplot above histogram ("rug", "violin")
#     opacity=0.65,
#     title="Temperature Distribution",
# )
# fig_hist.show()

# Box plot & Violin plot
# fig_box = px.box(df, x="asset", y="temp_c", color="asset", points="all")
# fig_violin = px.violin(df, x="asset", y="vibration", color="asset", box=True, points="outliers")

# Donut chart
# fig_pie = px.pie(df, names="asset", hole=0.45, title="Observation Share by Asset")


# =============================================================================
# 4. HEATMAPS & CORRELATION MATRICES (`px.imshow`)
# =============================================================================
# import plotly.express as px

# corr = df[["temp_c", "vibration", "pressure", "time_hr"]].corr()
# fig_hm = px.imshow(
#     corr,
#     text_auto=".2f",                    # Print values inside each cell
#     color_continuous_scale="RdBu_r",    # Diverging color scale
#     zmin=-1,
#     zmax=1,
#     aspect="auto",
#     title="Feature Correlation Matrix",
# )
# fig_hm.show()


# =============================================================================
# 5. GRAPH OBJECTS (`go.Figure`) — Fine-Grained Control
# =============================================================================
# import numpy as np
# import plotly.graph_objects as go

# x = np.linspace(0, 10, 100)
# fig = go.Figure()
# fig.add_trace(go.Scatter(x=x, y=np.sin(x), mode="lines", name="sin(x)", line=dict(width=2)))
# fig.add_trace(go.Scatter(x=x, y=np.cos(x), mode="lines+markers", name="cos(x)", marker=dict(size=4)))
# fig.add_hline(y=0.0, line_dash="dash", line_color="gray", annotation_text="Baseline")
# fig.add_vrect(x0=2, x1=4, fillcolor="orange", opacity=0.15, line_width=0, annotation_text="Window")
# fig.update_layout(
#     title="Custom Graph Objects Plot",
#     xaxis_title="Time (s)",
#     yaxis_title="Amplitude",
#     hovermode="x unified",              # Shows all series values at the same x
#     template="plotly_white",
# )
# fig.show()


# =============================================================================
# 6. SUBPLOTS & DUAL Y-AXES (`make_subplots`)
# =============================================================================
# import plotly.graph_objects as go
# from plotly.subplots import make_subplots

# fig = make_subplots(
#     rows=1,
#     cols=2,
#     subplot_titles=("Temperature (°C)", "Vibration (mm/s)"),
#     shared_xaxes=True,
# )
# fig.add_trace(go.Scatter(x=df["time_hr"], y=df["temp_c"], mode="lines", name="Temp"), row=1, col=1)
# fig.add_trace(go.Scatter(x=df["time_hr"], y=df["vibration"], mode="markers", name="Vib"), row=1, col=2)
# fig.update_layout(height=400, width=900, title_text="Side-by-Side Subplots", template="plotly_white")
# fig.show()

# Dual y-axes (secondary_y=True)
# fig_dual = make_subplots(specs=[[{"secondary_y": True}]])
# fig_dual.add_trace(go.Scatter(x=[1, 2, 3], y=[70, 75, 88], name="Temp (°C)"), secondary_y=False)
# fig_dual.add_trace(go.Bar(x=[1, 2, 3], y=[2.1, 3.4, 5.2], name="Vibration", opacity=0.5), secondary_y=True)
# fig_dual.update_yaxes(title_text="Temp (°C)", secondary_y=False)
# fig_dual.update_yaxes(title_text="Vibration (mm/s)", secondary_y=True)
# fig_dual.show()


# =============================================================================
# 7. THEMES, ANNOTATIONS, RANGE SLIDERS & AXES STYLING
# =============================================================================
# Common built-in templates:
#   "plotly", "plotly_white", "plotly_dark", "ggplot2", "seaborn", "simple_white"

# fig.update_layout(
#     template="plotly_dark",
#     font=dict(family="Arial", size=12),
#     legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
#     margin=dict(l=40, r=40, t=60, b=40),
# )
# fig.update_xaxes(rangeslider_visible=True)     # Add interactive zoom slider
# fig.update_yaxes(type="log")                   # Logarithmic y-axis
# fig.add_annotation(x=5, y=0.5, text="Peak Alert", showarrow=True, arrowhead=2)


# =============================================================================
# 8. 3D SCATTER & FINANCIAL CANDLESTICK PLOTS
# =============================================================================
# import plotly.express as px
# import plotly.graph_objects as go

# 3D interactive scatter
# fig_3d = px.scatter_3d(df, x="temp_c", y="vibration", z="pressure", color="asset")
# fig_3d.show()

# Candlestick chart (OHLC financial/time-series data)
# fig_cs = go.Figure(data=[go.Candlestick(
#     x=ohlc_df["date"],
#     open=ohlc_df["open"],
#     high=ohlc_df["high"],
#     low=ohlc_df["low"],
#     close=ohlc_df["close"],
# )])
# fig_cs.update_layout(xaxis_rangeslider_visible=False, title="OHLC Candlestick")
# fig_cs.show()


# =============================================================================
# 9. EXPORTING FIGURES (Interactive HTML, Static PNG/PDF, JSON)
# =============================================================================
# Save as standalone interactive HTML file (opens in any browser — no server needed)
# fig.write_html("interactive_chart.html", include_plotlyjs="cdn")

# Save as static image (requires `pip install kaleido`)
# fig.write_image("chart.png", scale=2)   # Also supports .pdf, .svg, .jpg

# Serialize figure spec to JSON string (useful for web apps / APIs)
# fig_json = fig.to_json()


if __name__ == "__main__":
    print("Plotly cheat sheet loaded cleanly (syntax OK)!")
