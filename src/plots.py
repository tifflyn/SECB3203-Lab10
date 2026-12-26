"""Week 11 - honest, reusable figure functions (they accept and return an Axes)."""
from pathlib import Path

import matplotlib.pyplot as plt

BRAND = "#8A0D3C"


def _axes(ax):
    if ax is None:
        _, ax = plt.subplots()
    return ax


def plot_gc_histogram(values, ax=None):
    """Histogram of GC percentage values."""
    ax = _axes(ax)
    ax.hist(values, bins=10, color=BRAND, edgecolor="white")  # bins=10 counts every value
    ax.set_xlabel("GC content (%)")                           # Must include "GC" and "%"
    ax.set_ylabel("Count")                                    # Describe what is counted
    ax.set_title("GC content distribution")                   # Non-empty descriptive title
    return ax


def plot_group_scatter(df, x: str, y: str, group: str, ax=None):
    """Scatter plot of two columns, one colour per group, with a legend."""
    ax = _axes(ax)

# Loop over groups in the DataFrame; each ax.scatter() creates 1 collection + auto-advances colour
    for name, sub in df.groupby(group):
        ax.scatter(sub[x], sub[y], label=str(name))

    ax.set_xlabel(x)                      # MUST be exactly the column name x
    ax.set_ylabel(y)                      # MUST be exactly the column name y
    ax.set_title(f"{y} vs {x} by {group}")
    ax.legend(title=group)                # Creates legend using the label= strings
    return ax


def plot_qc_counts(counts: dict[str, int], ax=None):
    """Bar chart of QC decisions; the y axis starts at zero."""
    ax = _axes(ax)

    labels = list(counts.keys())          # Preserves dictionary insertion order
    heights = list(counts.values())

    ax.bar(labels, heights, color=BRAND)  # Sets tick labels & bar heights in order
    ax.set_ylim(bottom=0)                 # Explicitly guarantees y-axis starts at 0
    ax.set_ylabel("Number of reads")      # Describe what is counted
    ax.set_title("QC read counts")        # Non-empty title
    return ax


def save_figure(fig, path, dpi: int = 300) -> Path:
    """Save a figure, creating the parent folder, and return the path."""
    raise NotImplementedError("TODO: implement save_figure")
