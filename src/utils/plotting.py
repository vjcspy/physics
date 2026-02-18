"""
Plotting utilities — consistent style for physics notebooks.
"""
import matplotlib.pyplot as plt
import numpy as np


def setup_style():
    """Apply a clean, consistent plot style."""
    plt.rcParams.update({
        "figure.figsize": (10, 6),
        "figure.dpi": 100,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.size": 12,
    })


def plot_xy(x, y, xlabel="x", ylabel="y", title="", label=None, ax=None, **kwargs):
    """Quick x-y plot with sensible defaults."""
    if ax is None:
        fig, ax = plt.subplots()
    ax.plot(x, y, label=label, **kwargs)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title)
    if label:
        ax.legend()
    return ax


def plot_vectors(vectors, origin=(0, 0), colors=None, labels=None, ax=None):
    """Plot 2-D vectors from a common origin."""
    if ax is None:
        fig, ax = plt.subplots()
    for i, v in enumerate(vectors):
        color = colors[i] if colors else None
        label = labels[i] if labels else None
        ax.quiver(*origin, *v, angles="xy", scale_units="xy", scale=1,
                  color=color, label=label)
    all_coords = np.array(vectors)
    margin = max(np.abs(all_coords).max() * 0.2, 1)
    ax.set_xlim(-margin, np.abs(all_coords[:, 0]).max() + margin)
    ax.set_ylim(-margin, np.abs(all_coords[:, 1]).max() + margin)
    ax.set_aspect("equal")
    if labels:
        ax.legend()
    return ax
