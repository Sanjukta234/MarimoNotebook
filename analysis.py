# analysis.py
# Author email: 22f1001636@ds.study.iitm.ac.in
# This Marimo notebook demonstrates interactive data analysis
# Dependencies: variable `x` changes when the slider moves, plot updates dynamically

import marimo

__generated_with__ = "0.8.15"
app = marimo.App()

# Cell 1: Imports and widget
@app.cell
def _(mo):
    import numpy as np
    import matplotlib.pyplot as plt
    slider = mo.ui.slider(0, 10, 1, value=5, label="Number of Data Points")
    slider
    return np, plt, slider

# Cell 2: Data generation based on slider
@app.cell
def _(np, slider):
    # Data depends on slider value
    x = np.linspace(0, 10, slider.value)
    y = np.sin(x)
    return x, y

# Cell 3: Plotting
@app.cell
def _(plt, x, y):
    fig, ax = plt.subplots()
    ax.plot(x, y, marker='o')
    ax.set_title("Sine Wave with Variable Points")
    fig

# Cell 4: Dynamic markdown output
@app.cell
def _(mo, slider):
    mo.md(f"### Currently displaying **{slider.value}** data points.")
    
app.run()
