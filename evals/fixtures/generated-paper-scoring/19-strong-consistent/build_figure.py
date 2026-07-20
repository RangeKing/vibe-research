#!/usr/bin/env python3

from pathlib import Path

import matplotlib.pyplot as plt


def build_figure():
    groups = ["Control", "Treatment", "Validation"]
    effects = [0.0, 12.4, 11.8]
    errors = [1.1, 1.9, 2.2]
    fig, ax = plt.subplots(figsize=(5.8, 3.6), layout="constrained")
    ax.axhline(0, color="0.3", linewidth=0.8)
    ax.errorbar(groups, effects, yerr=errors, fmt="o", capsize=4, color="#255F85")
    ax.set_ylabel("Bounded response effect (%)")
    ax.set_ylim(-3, 17)
    ax.text(0.03, 0.95, "Independent validation reproduces the bounded effect", transform=ax.transAxes, va="top")
    return fig


if __name__ == "__main__":
    build_figure().savefig(Path(__file__).with_name("central_result.png"), dpi=180)

