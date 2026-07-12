#!/usr/bin/env python3

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path


def line_number(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def call_blocks(text: str, token: str) -> list[tuple[int, str]]:
    blocks: list[tuple[int, str]] = []
    start = 0
    while True:
        index = text.find(token, start)
        if index == -1:
            break
        paren = text.find("(", index)
        if paren == -1:
            break
        depth = 0
        end = paren
        in_string: str | None = None
        escaped = False
        while end < len(text):
            char = text[end]
            if in_string:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == in_string:
                    in_string = None
            else:
                if char in {"'", '"'}:
                    in_string = char
                elif char == "(":
                    depth += 1
                elif char == ")":
                    depth -= 1
                    if depth == 0:
                        end += 1
                        break
            end += 1
        blocks.append((index, text[index:end]))
        start = max(end, index + len(token))
    return blocks


def numeric_args(block: str) -> list[float]:
    after_paren = block.split("(", 1)[1] if "(" in block else block
    return [float(match.group(0)) for match in re.finditer(r"(?<![A-Za-z_])-?\d+(?:\.\d+)?", after_paren)]


def literal_text(block: str) -> str:
    try:
        expression = ast.parse(block, mode="eval").body
    except SyntaxError:
        return ""
    if not isinstance(expression, ast.Call):
        return ""

    fragments: list[str] = []
    for node in [*expression.args, *(keyword.value for keyword in expression.keywords)]:
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            fragments.append(node.value)
        elif isinstance(node, ast.JoinedStr):
            fragments.extend(
                value.value
                for value in node.values
                if isinstance(value, ast.Constant) and isinstance(value.value, str)
            )
    return " ".join(" ".join(fragments).split())


def has_auto_aspect_parameter(text: str) -> bool:
    return bool(
        re.search(
            r"def\s+\w+\([^)]*aspect\s*:[^=,\)]*=\s*['\"]auto['\"]",
            text,
            flags=re.DOTALL,
        )
    )


def local_plot_context(text: str, index: int) -> str:
    start = text.rfind("plt.subplots", 0, index)
    if start == -1:
        start = max(0, index - 1500)
    return text[start:index]


def bottom_margin(context: str) -> float | None:
    matches = re.findall(r"subplots_adjust\([^)]*bottom\s*=\s*([0-9.]+)", context, flags=re.DOTALL)
    if not matches:
        return None
    return float(matches[-1])


def check_file(
    path: Path,
    *,
    footer_threshold: float,
    caption_footer_threshold: float,
    caption_min_chars: int,
    allow_embedded_title: bool,
    allow_caption_footer: bool,
) -> list[str]:
    text = path.read_text(encoding="utf-8")
    warnings: list[str] = []
    auto_aspect_parameter = has_auto_aspect_parameter(text)

    if not allow_embedded_title:
        for index, _ in call_blocks(text, "suptitle"):
            warnings.append(
                f"{path}:{line_number(text, index)}: embedded figure title via suptitle; "
                "ordinary journal artwork should keep the brief title in the separate figure legend/caption"
            )

    for index, block in call_blocks(text, "imshow"):
        normalized = re.sub(r"\s+", "", block)
        line = line_number(text, index)
        has_global_lonlat_extent = "extent=[-180,180,-90,90]" in normalized
        uses_auto_aspect = (
            "aspect=\"auto\"" in normalized
            or "aspect='auto'" in normalized
            or ("aspect=aspect" in normalized and auto_aspect_parameter)
        )
        if has_global_lonlat_extent and uses_auto_aspect:
            warnings.append(
                f"{path}:{line}: global lon-lat imshow uses aspect='auto'; preserve map/data aspect "
                "with equal/data aspect or an explicit projection-aware box_aspect"
            )
        uses_fixed_risk_scale = (
            ("vmin=1" in normalized and "vmax=5" in normalized)
            and ("RISK_CMAP" in block or "risk_green_yellow_red" in text or "green_yellow_red" in text)
        )
        if uses_fixed_risk_scale:
            warnings.append(
                f"{path}:{line}: fixed 1-5 green-yellow-red risk scale; verify the plotted data use the "
                "low/mid/high color range or choose a calibrated/sequential norm"
            )

    for token in ("fig.text", "figtext"):
        for index, block in call_blocks(text, token):
            numbers = numeric_args(block)
            if len(numbers) < 2:
                continue
            y = numbers[1]
            rendered_text = literal_text(block)
            title_like_text = (
                not allow_embedded_title
                and y >= 0.90
                and len(rendered_text) >= 45
            )
            if title_like_text:
                warnings.append(
                    f"{path}:{line_number(text, index)}: embedded title-like top text "
                    f"({len(rendered_text)} chars, y={y:g}); keep the brief title in the separate "
                    "figure legend/caption"
                )
                continue
            caption_like_footer = (
                not allow_caption_footer
                and y <= caption_footer_threshold
                and len(rendered_text) >= caption_min_chars
            )
            if caption_like_footer:
                warnings.append(
                    f"{path}:{line_number(text, index)}: embedded caption-like footer "
                    f"({len(rendered_text)} chars, y={y:g}); move narrative explanation, methods, caveats, "
                    "and attribution to the separate figure legend/caption"
                )
                continue
            context = local_plot_context(text, index)
            margin = bottom_margin(context)
            local_constrained = "constrained_layout=True" in context and "constrained_layout=False" not in context
            lacks_reserved_footer = margin is None or margin < y + 0.06
            if y <= 0.035 or (y <= footer_threshold and (local_constrained or lacks_reserved_footer)):
                warnings.append(
                    f"{path}:{line_number(text, index)}: low fig.text y={y:g} without enough reserved footer space; "
                    "reserve a footer row or increase bottom margin so notes cannot collide with x tick labels"
                )

    return warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Smoke-check plotting source for common journal-artwork and figure-layout traps."
    )
    parser.add_argument("source", nargs="+", type=Path, help="Python plotting files to inspect")
    parser.add_argument("--footer-threshold", type=float, default=0.06, help="fig.text y position treated as footer-risk")
    parser.add_argument(
        "--caption-footer-threshold",
        type=float,
        default=0.12,
        help="fig.text y position below which long text is treated as a caption-like footer",
    )
    parser.add_argument(
        "--caption-min-chars",
        type=int,
        default=70,
        help="minimum literal text length treated as an embedded caption-like footer",
    )
    parser.add_argument(
        "--allow-embedded-title",
        action="store_true",
        help="allow an in-art suptitle for an explicit exception such as a graphical abstract",
    )
    parser.add_argument(
        "--allow-caption-footer",
        action="store_true",
        help="allow long footer prose when an explicit target format requires it; collision checks still apply",
    )
    args = parser.parse_args()

    warnings: list[str] = []
    for path in args.source:
        if not path.exists():
            warnings.append(f"{path}: file does not exist")
            continue
        if path.suffix.lower() != ".py":
            warnings.append(f"{path}: not a Python source file")
            continue
        warnings.extend(
            check_file(
                path,
                footer_threshold=args.footer_threshold,
                caption_footer_threshold=args.caption_footer_threshold,
                caption_min_chars=args.caption_min_chars,
                allow_embedded_title=args.allow_embedded_title,
                allow_caption_footer=args.allow_caption_footer,
            )
        )

    for warning in warnings:
        print(f"WARNING: {warning}")
    return 1 if warnings else 0


if __name__ == "__main__":
    sys.exit(main())
