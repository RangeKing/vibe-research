#!/usr/bin/env python3

"""Renderer-level smoke checks for legends that cover plotted data.

The check operates on a fully constructed Matplotlib Figure.  It deliberately
uses display coordinates after ``canvas.draw()`` because legend placement can
change with figure size, fonts, layout engines, and the final set of artists.
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class LegendOverlap:
    axes_index: int
    legend_kind: str
    artist_type: str
    artist_label: str

    def describe(self) -> str:
        label = f" ({self.artist_label})" if self.artist_label else ""
        return (
            f"axes {self.axes_index}: {self.legend_kind} overlaps "
            f"{self.artist_type}{label}"
        )


def _padded_bbox(bbox: Any, pad_pixels: float) -> Any:
    from matplotlib.transforms import Bbox

    return Bbox.from_extents(
        bbox.x0 - pad_pixels,
        bbox.y0 - pad_pixels,
        bbox.x1 + pad_pixels,
        bbox.y1 + pad_pixels,
    )


def _artist_label(artist: Any) -> str:
    getter = getattr(artist, "get_label", None)
    label = getter() if callable(getter) else ""
    if not isinstance(label, str) or label.startswith("_"):
        return ""
    return label


def _artist_type(artist: Any) -> str:
    """Return a stable public Matplotlib collection type across releases."""

    from matplotlib.collections import PathCollection, PolyCollection

    if isinstance(artist, PolyCollection):
        return "PolyCollection"
    if isinstance(artist, PathCollection):
        return "PathCollection"
    return type(artist).__name__


def _line_hits_bbox(line: Any, bbox: Any) -> bool:
    if not line.get_visible() or line.get_path().vertices.size == 0:
        return False
    display_path = line.get_path().transformed(line.get_transform())
    return bool(display_path.intersects_bbox(bbox, filled=False))


def _collection_hits_bbox(collection: Any, bbox: Any) -> bool:
    if not collection.get_visible():
        return False

    # Scatter-like collections store marker centers as offsets.  Checking the
    # centers against a slightly padded legend box is stable and avoids using
    # the collection-wide data bounds, which would create many false positives.
    offsets = collection.get_offsets()
    if type(collection).__name__ == "PathCollection" and offsets is not None and len(offsets) > 0:
        display_offsets = collection.get_offset_transform().transform(offsets)
        if any(bbox.contains(float(x), float(y)) for x, y in display_offsets):
            return True

    # PolyCollections (for example fill_between confidence bands) carry their
    # geometry in paths and need a path-versus-box intersection check.
    transform = collection.get_transform()
    for path in collection.get_paths():
        if path.vertices.size and path.transformed(transform).intersects_bbox(bbox, filled=True):
            return True
    return False


def _patch_hits_bbox(patch: Any, bbox: Any, renderer: Any) -> bool:
    if not patch.get_visible():
        return False
    patch_bbox = patch.get_window_extent(renderer)
    return bool(patch_bbox.width > 0 and patch_bbox.height > 0 and patch_bbox.overlaps(bbox))


def legend_overlap_report(fig: Any, *, pad_pixels: float = 3.0) -> list[LegendOverlap]:
    """Return plotted artists hidden by an in-axes legend.

    Figure-level or axes-level legends that sit completely outside a data axes
    are ignored.  Lines, scatter/path collections, confidence-band polygons,
    and data patches such as bars are checked.  This is a smoke test, so a pass
    still needs a final visual inspection of the exported artwork.
    """

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    report: list[LegendOverlap] = []
    seen: set[tuple[int, int, int]] = set()

    axes_legends = [(ax, ax.get_legend(), "axes legend") for ax in fig.axes if ax.get_legend() is not None]
    figure_legends = [
        (ax, legend, "figure legend")
        for legend in fig.legends
        for ax in fig.axes
    ]

    for ax, legend, legend_kind in [*axes_legends, *figure_legends]:
        axes_index = fig.axes.index(ax)
        axes_bbox = ax.get_window_extent(renderer)
        legend_bbox = _padded_bbox(legend.get_window_extent(renderer), pad_pixels)
        if not axes_bbox.overlaps(legend_bbox):
            continue

        for artist in ax.lines:
            if _line_hits_bbox(artist, legend_bbox):
                key = (axes_index, id(legend), id(artist))
                if key not in seen:
                    seen.add(key)
                    report.append(
                        LegendOverlap(axes_index, legend_kind, _artist_type(artist), _artist_label(artist))
                    )

        for artist in ax.collections:
            if _collection_hits_bbox(artist, legend_bbox):
                key = (axes_index, id(legend), id(artist))
                if key not in seen:
                    seen.add(key)
                    report.append(
                        LegendOverlap(axes_index, legend_kind, _artist_type(artist), _artist_label(artist))
                    )

        for artist in ax.patches:
            if _patch_hits_bbox(artist, legend_bbox, renderer):
                key = (axes_index, id(legend), id(artist))
                if key not in seen:
                    seen.add(key)
                    report.append(
                        LegendOverlap(axes_index, legend_kind, _artist_type(artist), _artist_label(artist))
                    )

    return report


def assert_no_legend_data_overlap(fig: Any, *, pad_pixels: float = 3.0) -> None:
    """Raise AssertionError when a legend covers plotted marks."""

    report = legend_overlap_report(fig, pad_pixels=pad_pixels)
    if not report:
        return
    details = "; ".join(item.describe() for item in report)
    raise AssertionError(
        "legend-data overlap detected after final layout: "
        f"{details}. Move the legend to a reserved external row/column, use direct labels, "
        "or choose a verified zero-overlap in-axes position; loc='best' alone is not proof."
    )


def _load_figure(source: Path, factory_name: str) -> Any:
    module_name = f"_vibe_research_legend_check_{source.stem}"
    spec = importlib.util.spec_from_file_location(module_name, source)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load plotting source: {source}")
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(source.parent))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.pop(0)

    factory = getattr(module, factory_name, None)
    if not callable(factory):
        raise RuntimeError(
            f"{source} must expose a no-argument {factory_name}() that returns the final Matplotlib Figure"
        )
    result = factory()
    if hasattr(result, "canvas") and hasattr(result, "axes"):
        return result
    if isinstance(result, (tuple, list)):
        for item in result:
            if hasattr(item, "canvas") and hasattr(item, "axes"):
                return item
    raise RuntimeError(f"{factory_name}() did not return a Matplotlib Figure")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check final Matplotlib legend geometry against plotted data artists."
    )
    parser.add_argument("source", type=Path, help="Python plotting module exposing build_figure()")
    parser.add_argument("--factory", default="build_figure", help="no-argument Figure factory name")
    parser.add_argument("--pad-pixels", type=float, default=3.0, help="clearance around each legend box")
    args = parser.parse_args()

    if not args.source.exists() or args.source.suffix.lower() != ".py":
        print(f"ERROR: plotting source must be an existing .py file: {args.source}", file=sys.stderr)
        return 2
    try:
        fig = _load_figure(args.source.resolve(), args.factory)
        report = legend_overlap_report(fig, pad_pixels=args.pad_pixels)
    except Exception as exc:
        print(f"ERROR: cannot inspect final legend geometry: {exc}", file=sys.stderr)
        return 2

    for item in report:
        print(f"WARNING: {item.describe()}")
    return 1 if report else 0


__all__ = ["LegendOverlap", "legend_overlap_report", "assert_no_legend_data_overlap"]


if __name__ == "__main__":
    sys.exit(main())
