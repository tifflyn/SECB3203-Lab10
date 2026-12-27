import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    from plots import (
        plot_gc_histogram,
        plot_group_scatter,
        plot_qc_counts,
        save_figure,
    )

    qc = pd.read_csv("data/qc_records.csv")
    expr = pd.read_csv("data/expression_ml.csv")

    passed = (qc["length"] >= 500) & (qc["n_count"] <= 10)
    qc_counts = {
        "pass": int(passed.sum()),
        "flagged": int((~passed).sum()),
    }

    fig, ax = plt.subplots()
    plot_gc_histogram(qc["gc_percent"], ax=ax)
    save_figure(fig, "results/gc_hist.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots()
    plot_group_scatter(expr, "gene_A", "gene_B", "condition", ax=ax)
    save_figure(fig, "results/group_scatter.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots()
    plot_qc_counts(qc_counts, ax=ax)
    save_figure(fig, "results/qc_counts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()