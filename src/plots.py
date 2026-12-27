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
    ax.hist(values, bins=10, color=BRAND, edgecolor="white") 
    ax.set_xlabel("GC content (%)")                           
    ax.set_ylabel("Count")                                    
    ax.set_title("GC content distribution")
    ax.yaxis.get_major_locator().set_params(integer=True)  
    return ax


def plot_group_scatter(df, x: str, y: str, group: str, ax=None):
    """Scatter plot of two columns, one colour per group, with a legend."""
    ax = _axes(ax)

    for name, sub in df.groupby(group):
        ax.scatter(sub[x], sub[y], label=str(name))

    ax.set_xlabel(x)                      
    ax.set_ylabel(y)                      
    ax.set_title(f"{y} vs {x} by {group}")
    ax.legend(title=group)                
    return ax


def plot_qc_counts(counts: dict[str, int], ax=None):
    """Bar chart of QC decisions; the y axis starts at zero."""
    ax = _axes(ax)

    labels = list(counts.keys())          
    heights = list(counts.values())

    ax.bar(labels, heights, color=BRAND)  
    ax.set_ylim(bottom=0)                 
    ax.set_ylabel("Number of reads")      
    ax.set_title("QC read counts")
    ax.set_xlabel("QC decision")
    ax.set_axisbelow(True)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    return ax


def save_figure(fig, path, dpi: int = 300) -> Path:
    """Save a figure, creating the parent folder, and return the path."""
    out = Path(path)                                   
    out.parent.mkdir(parents=True, exist_ok=True)      
    fig.savefig(out, dpi=dpi, bbox_inches="tight")     
    return out                                         
