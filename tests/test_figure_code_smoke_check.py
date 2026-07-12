from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts" / "figure_code_smoke_check.py"


class FigureCodeSmokeCheckTests(unittest.TestCase):
    def run_checker(self, source: str, *extra_args: str) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "plot.py"
            path.write_text(source, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(CHECKER), str(path), *extra_args],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_flags_embedded_title_and_caption_like_footer(self) -> None:
        result = self.run_checker(
            """
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.30)
fig.suptitle("A sentence-length result headline that belongs in the figure legend")
fig.text(
    0.02,
    0.02,
    "Panel a shows the model result; whiskers span the low-to-high scenarios; "
    "the upper value is a sensitivity bound rather than an achievable outcome.",
)
"""
        )

        self.assertEqual(result.returncode, 1)
        self.assertIn("embedded figure title", result.stdout)
        self.assertIn("embedded caption-like footer", result.stdout)
        self.assertIn("separate figure legend/caption", result.stdout)

    def test_accepts_interpretation_essential_chart_text(self) -> None:
        result = self.run_checker(
            """
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.set_title("Treatment A")
ax.set_xlabel("Time (d)")
ax.set_ylabel("Response (%)")
ax.text(0.5, 0.5, "n = 24")
"""
        )

        self.assertEqual(result.returncode, 0, result.stdout)

    def test_flags_title_like_figtext_at_top(self) -> None:
        result = self.run_checker(
            """
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
plt.figtext(0.02, 0.97, "A long narrative result headline drawn manually across the top of the figure")
"""
        )

        self.assertEqual(result.returncode, 1)
        self.assertIn("embedded title-like top text", result.stdout)

    def test_explicit_exception_can_allow_title_and_footer_style_checks(self) -> None:
        result = self.run_checker(
            """
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.30)
fig.suptitle("Graphical abstract headline")
fig.text(
    0.02,
    0.12,
    "A deliberately long compositional note used only because the requested target format "
    "explicitly requires explanatory text within the artwork itself.",
)
""",
            "--allow-embedded-title",
            "--allow-caption-footer",
        )

        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
