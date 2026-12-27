import matplotlib
import pytest

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from matplotlib.patches import Rectangle
from plots import plot_gc_histogram


@pytest.fixture(autouse=True)
def _close_figures():
    yield
    plt.close("all")

def test_correct_axes():
    _, ax = plt.subplots()
    out = plot_gc_histogram([40, 50, 50, 60], ax=ax)
    assert out is ax 

def test_no_extra_figure():
    _, ax = plt.subplots()
    before = len(plt.get_fignums())
    out = plot_gc_histogram([40, 50, 50, 60], ax=ax)
    assert out is ax
    assert len(plt.get_fignums()) == before

def test_histogram_value_counted():
    values = [40, 50, 50, 60]
    _, ax = plt.subplots()
    plot_gc_histogram(values, ax=ax)
    bars = [p for p in ax.patches if isinstance(p, Rectangle)]
    assert sum(p.get_height() for p in bars) == len(values)