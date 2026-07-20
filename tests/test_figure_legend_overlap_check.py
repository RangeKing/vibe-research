from __future__ import annotations

import importlib.util
import unittest


HAS_MATPLOTLIB = importlib.util.find_spec("matplotlib") is not None


@unittest.skipUnless(HAS_MATPLOTLIB, "matplotlib is required for renderer-level legend overlap tests")
class FigureLegendOverlapCheckTests(unittest.TestCase):
    def test_detects_line_hidden_by_center_legend(self) -> None:
        import matplotlib.pyplot as plt

        from scripts.figure_legend_overlap_check import legend_overlap_report

        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot([0, 1, 2], [0.5, 0.5, 0.5], label="Observed")
        ax.set_ylim(0, 1)
        ax.legend(loc="center")

        report = legend_overlap_report(fig)
        plt.close(fig)

        self.assertTrue(report)
        self.assertTrue(any(item.artist_type == "Line2D" for item in report))

    def test_accepts_legend_in_reserved_external_zone(self) -> None:
        import matplotlib.pyplot as plt

        from scripts.figure_legend_overlap_check import assert_no_legend_data_overlap

        fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
        ax.plot([0, 1, 2], [0.5, 0.5, 0.5], label="Observed")
        ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1.0))

        assert_no_legend_data_overlap(fig)
        plt.close(fig)

    def test_detects_confidence_band_hidden_by_legend(self) -> None:
        import matplotlib.pyplot as plt

        from scripts.figure_legend_overlap_check import legend_overlap_report

        fig, ax = plt.subplots(figsize=(5, 3))
        ax.fill_between([0, 1, 2], [0.4, 0.4, 0.4], [0.6, 0.6, 0.6], label="95% CI")
        ax.set_ylim(0, 1)
        ax.legend(loc="center")

        report = legend_overlap_report(fig)
        plt.close(fig)

        self.assertTrue(any(item.artist_type == "PolyCollection" for item in report))

    def test_accepts_verified_empty_inaxes_position(self) -> None:
        import matplotlib.pyplot as plt

        from scripts.figure_legend_overlap_check import assert_no_legend_data_overlap

        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot([0, 1, 2], [0.1, 0.1, 0.1], label="Observed")
        ax.set_ylim(0, 1)
        ax.legend(loc="upper right")

        assert_no_legend_data_overlap(fig)
        plt.close(fig)


if __name__ == "__main__":
    unittest.main()
