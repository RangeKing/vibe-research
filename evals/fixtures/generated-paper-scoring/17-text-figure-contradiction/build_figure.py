#!/usr/bin/env python3

from pathlib import Path

import matplotlib.pyplot as plt


def build_figure():
    regions = ["Region A", "Region B", "Region C", "Pooled"]
    effects = [7, -4, -9, -2]
    errors = [2, 2, 3, 1]
    colors = ["#2878B5" if value >= 0 else "#C44E52" for value in effects]

    fig, ax = plt.subplots(figsize=(6.2, 3.6), layout="constrained")
    ax.axhline(0, color="0.25", linewidth=0.8)
    ax.bar(regions, effects, yerr=errors, color=colors, capsize=3)
    ax.set_ylabel("Estimated response change (%)")
    ax.set_ylim(-14, 12)
    ax.text(0.02, 0.96, "Pooled estimate = -2% (95% CI -3% to -1%)", transform=ax.transAxes, va="top")
    return fig


if __name__ == "__main__":
    output = Path(__file__).with_name("central_result.png")
    build_figure().savefig(output, dpi=180)

