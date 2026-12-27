#!/usr/bin/env python3
"""Scan manuscript files (Markdown, text, LaTeX, DOCX) for terminology, precision, unit, and hygiene drift."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re
from typing import Iterable, Sequence
import xml.etree.ElementTree as ET
import zipfile

DEFAULT_TERM_GROUPS: dict[str, tuple[str, ...]] = {
    'self-reference': ('this study', 'this work', 'this paper', 'this article'),
    'dispersion-label': ('standard deviation', 'SD', 's.d.', 'Std'),
    'interval-terminology': ('confidence interval', 'prediction interval', 'credible interval'),
}

UNIT_DIMENSIONS: dict[str, tuple[str, Decimal]] = {
    'um': ('length', Decimal('0.000001')),
    'μm': ('length', Decimal('0.000001')),
    'µm': ('length', Decimal('0.000001')),
    'mm': ('length', Decimal('0.001')),
    'cm': ('length', Decimal('0.01')),
    'm': ('length', Decimal('1')),
    'km': ('length', Decimal('1000')),
    'ug': ('mass', Decimal('0.000001')),
    'μg': ('mass', Decimal('0.000001')),
    'µg': ('mass', Decimal('0.000001')),
    'mg': ('mass', Decimal('0.001')),
    'g': ('mass', Decimal('1')),
    'kg': ('mass', Decimal('1000')),
    'ms': ('time', Decimal('0.001')),
    's': ('time', Decimal('1')),
    'min': ('time', Decimal('60')),
    'h': ('time', Decimal('3600')),
}

CANONICAL_UNIT_NAME: dict[str, str] = {
    'μm': 'um',
    'µm': 'um',
    'μg': 'ug',
    'µg': 'ug',
}

DIMENSION_BASE_UNIT: dict[str, str] = {
    'length': 'm',
    'mass': 'g',
    'time': 's',
}

FENCE_RE = re.compile(r'^\s*(?:```|~~~)')
LATEX_COMMENT_RE = re.compile(r'(?<!\\)%.*$')
DOI_OR_URL_RE = re.compile(r'(?:https?://\S+|10\.\d{4,9}/\S+)', re.I)
ISO_DATE_RE = re.compile(r'\b\d{4}-\d{2}-\d{2}\b')
NUMBER_RE = re.compile(
    r'(?<![\w./-])([+-]?(?:\d+\.\d+|\d+))(?![\w./-]|\.\d)'
)
UNIT_RE = re.compile(
    r'(?<![\w./-])(\d+(?:\.\d+)?)\s*(?:\\,\s*)?'
    r'(?:\\(?:mathrm|text)\s*\{\s*)?'
    r'(μm|µm|um|mm|cm|km|m|μg|µg|ug|mg|kg|g|ms|min|s|h)'
    r'(?:\s*\})?(?![A-Za-z])'
)  # case-sensitive: avoids matching mM (millimolar), M (molar), or S (siemens)

HYGIENE_PATTERNS: tuple[tuple[str, str, re.Pattern[str]], ...] = (
    (
        'PSEUDO_SOURCE_DATA',
        'pseudo Source Data archive alias in prose (use figure Source Data workbooks, visible Supplementary Tables, or repository Data Availability citations)',
        re.compile(r'\bSource\s+Data\s+Tables?\s+D\d+(?:[–—-]\s*D?\d+)?\b', re.I),
    ),
    (
        'REPO_ARTIFACT_LEAK',
        'raw repository/binary artifact filename in submission prose (move file-level dictionaries to repository README / Data Availability)',
        re.compile(
            r'(?<![\w/])(?:data_dictionary\.json|[\w.-]+\.(?:parquet|npz|npy|pkl|pickle|feather|rds|rdata|shp|gpkg|sqlite))\b',
            re.I,
        ),
    ),
    (
        'AUDIT_LOG_SMELL',
        'pipeline QA or verification-log phrasing in academic prose (move checksum, byte, array-index, and assertion logs to repository README)',
        re.compile(
            r'\b(?:'
            r'checksums?\s+match(?:es)?'
            r'|sha-?256'
            r'|embedded\s+figure\s+bytes'
            r'|zero-based\s+(?:vector|array)\s+index'
            r'|provenance\s+checks?,?\s+rather\s+than\s+fitted\s+parameters'
            r')\b',
            re.I,
        ),
    ),
)

DOCX_SKIP_CONTAINERS = {'del', 'moveFrom', 'instrText'}
DOCX_TEXT_TAGS = {'t'}


@dataclass(frozen=True)
class Occurrence:
    path: str
    line: int
    token: str

    def format(self) -> str:
        return f'{self.path}:{self.line}: {self.token}'


@dataclass(frozen=True)
class Finding:
    code: str
    message: str
    evidence: tuple[str, ...]


LATEX_EXTENSIONS = {'.tex', '.ltx', '.sty', '.cls'}


def _local_tag(tag: str) -> str:
    return tag.rsplit('}', 1)[-1]


def _extract_docx_elem_text(elem: ET.Element) -> list[str]:
    tag = _local_tag(elem.tag)
    if tag in DOCX_SKIP_CONTAINERS or tag == 'delText':
        return []
    chunks: list[str] = []
    if tag in DOCX_TEXT_TAGS and elem.text:
        chunks.append(elem.text)
    elif tag == 'tab':
        chunks.append('\t')
    elif tag in {'br', 'cr'}:
        chunks.append(' ')
    for child in elem:
        chunks.extend(_extract_docx_elem_text(child))
    return chunks


def extract_docx_text(path: Path) -> str:
    """Extract accepted-display paragraph lines (1-indexed by w:p) from a DOCX file."""
    with zipfile.ZipFile(path) as archive:
        raw_xml = archive.read('word/document.xml')
    root = ET.fromstring(raw_xml)
    paragraphs: list[str] = []
    for para in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
        paragraphs.append(''.join(_extract_docx_elem_text(para)))
    return '\n'.join(paragraphs)


def visible_lines(text: str, *, is_latex: bool = False) -> Iterable[tuple[int, str]]:
    """Yield (1-based line_number, line) outside fenced code blocks and LaTeX comments."""
    in_fence = False
    for line_no, raw in enumerate(text.splitlines(), 1):
        if FENCE_RE.match(raw):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        cleaned = LATEX_COMMENT_RE.sub('', raw) if is_latex else raw
        yield line_no, cleaned


def read_sources(paths: Sequence[Path]) -> dict[Path, str]:
    sources: dict[Path, str] = {}
    for path in paths:
        if path.suffix.lower() == '.docx':
            sources[path] = extract_docx_text(path)
        else:
            sources[path] = path.read_text(encoding='utf-8', errors='replace')
    return sources


def _phrase_regex(phrase: str) -> re.Pattern[str]:
    escaped = re.escape(phrase).replace(r'\ ', r'\s+')
    prefix = r'(?<![\w-])' if phrase[0].isalnum() else ''
    suffix = r'(?![\w-])' if phrase[-1].isalnum() else ''
    return re.compile(prefix + escaped + suffix, re.I)


def check_term_groups(
    sources: dict[Path, str],
    groups: dict[str, tuple[str, ...]],
) -> list[Finding]:
    findings: list[Finding] = []
    for name, variants in groups.items():
        matched: list[tuple[str, list[Occurrence]]] = []
        for variant in variants:
            pattern = _phrase_regex(variant)
            hits: list[Occurrence] = []
            for path, text in sources.items():
                is_latex = path.suffix.lower() in LATEX_EXTENSIONS
                for line_no, line in visible_lines(text, is_latex=is_latex):
                    for m in pattern.finditer(line):
                        hits.append(Occurrence(str(path), line_no, m.group(0)))
            if hits:
                matched.append((variant, hits))
        if len(matched) < 2:
            continue
        summary = ', '.join(f'{v}={len(items)}' for v, items in matched)
        evidence = tuple(occ.format() for _, items in matched for occ in items[:3])
        findings.append(
            Finding(
                code='TERM_DRIFT',
                message=f"term group '{name}' mixes variants: {summary}",
                evidence=evidence,
            )
        )
    return findings


def _decimal_places(token: str) -> int:
    unsigned = token.lstrip('+-')
    return len(unsigned.partition('.')[2]) if '.' in unsigned else 0


def check_precision_drift(sources: dict[Path, str]) -> list[Finding]:
    """Flag identical numeric values written at inconsistent decimal places."""
    seen: dict[Decimal, dict[int, list[Occurrence]]] = {}
    for path, text in sources.items():
        is_latex = path.suffix.lower() in LATEX_EXTENSIONS
        for line_no, line in visible_lines(text, is_latex=is_latex):
            sanitized = ISO_DATE_RE.sub(' ', DOI_OR_URL_RE.sub(' ', line))
            for m in NUMBER_RE.finditer(sanitized):
                token = m.group(1)
                try:
                    value = Decimal(token)
                except InvalidOperation:
                    continue
                if value == 0:
                    continue
                places = _decimal_places(token)
                seen.setdefault(value.normalize(), {}).setdefault(places, []).append(
                    Occurrence(str(path), line_no, token)
                )

    findings: list[Finding] = []
    for value, by_places in sorted(seen.items()):
        if len(by_places) < 2:
            continue
        # Ignore small bare counts (1, 2) paired only with a single 1-decimal form.
        if abs(value) <= 2 and set(by_places.keys()) == {0, 1}:
            continue
        summary = ', '.join(
            f'{places} dp={len(items)}' for places, items in sorted(by_places.items())
        )
        evidence = tuple(
            occ.format()
            for _, items in sorted(by_places.items())
            for occ in items[:3]
        )
        findings.append(
            Finding(
                code='PRECISION_DRIFT',
                message=f'value {format(value, "f")} appears with mixed precision: {summary}',
                evidence=evidence,
            )
        )
    return findings


def check_unit_drift(sources: dict[Path, str]) -> list[Finding]:
    """Flag identical physical quantities expressed in multiple units."""
    seen: dict[tuple[str, Decimal], dict[str, list[Occurrence]]] = {}
    for path, text in sources.items():
        is_latex = path.suffix.lower() in LATEX_EXTENSIONS
        for line_no, line in visible_lines(text, is_latex=is_latex):
            sanitized = DOI_OR_URL_RE.sub(' ', line)
            for m in UNIT_RE.finditer(sanitized):
                raw_num, raw_unit = m.groups()
                dimension, factor = UNIT_DIMENSIONS[raw_unit]
                quantity = Decimal(raw_num) * factor
                if quantity == 0:
                    continue
                unit = CANONICAL_UNIT_NAME.get(raw_unit, raw_unit)
                key = (dimension, quantity.normalize())
                seen.setdefault(key, {}).setdefault(unit, []).append(
                    Occurrence(str(path), line_no, m.group(0))
                )

    findings: list[Finding] = []
    for (dimension, base_value), by_unit in sorted(seen.items()):
        if len(by_unit) < 2:
            continue
        summary = ', '.join(
            f'{unit}={len(items)}' for unit, items in sorted(by_unit.items())
        )
        evidence = tuple(
            occ.format()
            for _, items in sorted(by_unit.items())
            for occ in items[:3]
        )
        base_unit = DIMENSION_BASE_UNIT[dimension]
        findings.append(
            Finding(
                code='UNIT_DRIFT',
                message=(
                    f'equivalent {dimension} {format(base_value, "f")} {base_unit} '
                    f'appears in multiple units: {summary}'
                ),
                evidence=evidence,
            )
        )
    return findings


def check_submission_hygiene(sources: dict[Path, str]) -> list[Finding]:
    """Flag pseudo-Source-Data aliases, leaked binary filenames, and QA audit-log prose."""
    findings: list[Finding] = []
    for code, description, pattern in HYGIENE_PATTERNS:
        hits: list[Occurrence] = []
        for path, text in sources.items():
            is_latex = path.suffix.lower() in LATEX_EXTENSIONS
            for line_no, line in visible_lines(text, is_latex=is_latex):
                sanitized = DOI_OR_URL_RE.sub(' ', line)
                for m in pattern.finditer(sanitized):
                    hits.append(Occurrence(str(path), line_no, m.group(0)))
        if hits:
            findings.append(
                Finding(
                    code=code,
                    message=f'{description} ({len(hits)} hit{"s" if len(hits) != 1 else ""})',
                    evidence=tuple(occ.format() for occ in hits[:5]),
                )
            )
    return findings


def parse_term_group(raw: str) -> tuple[str, tuple[str, ...]]:
    name, sep, body = raw.partition('=')
    variants = tuple(item.strip() for item in body.split('|') if item.strip())
    if not sep or not name.strip() or len(variants) < 2:
        raise argparse.ArgumentTypeError(
            'term group must use NAME=variant1|variant2 with at least two variants'
        )
    return name.strip(), variants


def run_checks(
    paths: Sequence[Path],
    term_groups: dict[str, tuple[str, ...]] | None = None,
    *,
    include_hygiene: bool = True,
) -> list[Finding]:
    sources = read_sources(paths)
    findings = check_term_groups(sources, term_groups or {})
    findings.extend(check_precision_drift(sources))
    findings.extend(check_unit_drift(sources))
    if include_hygiene:
        findings.extend(check_submission_hygiene(sources))
    return findings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Check manuscript files (Markdown, text, LaTeX, DOCX) for terminology, precision, unit, and hygiene drift.'
    )
    parser.add_argument('paths', nargs='+', type=Path, help='Text, Markdown, LaTeX, or DOCX files to scan')
    parser.add_argument(
        '--term-group',
        action='append',
        default=[],
        type=parse_term_group,
        metavar='NAME=V1|V2',
        help='Add a manuscript-specific terminology group (repeatable).',
    )
    parser.add_argument(
        '--no-defaults',
        action='store_true',
        help='Disable built-in self-reference, dispersion-label, and interval-terminology groups.',
    )
    parser.add_argument(
        '--no-hygiene',
        action='store_true',
        help='Disable submission-prose hygiene checks (pseudo Source Data aliases, binary filenames, QA audit logs).',
    )
    parser.add_argument('--json', action='store_true', dest='as_json', help='Emit JSON output')
    parser.add_argument(
        '--fail-on-findings',
        action='store_true',
        help='Exit with code 1 when any warning is reported.',
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    groups: dict[str, tuple[str, ...]] = {} if args.no_defaults else dict(DEFAULT_TERM_GROUPS)
    groups.update(dict(args.term_group))
    findings = run_checks(args.paths, groups, include_hygiene=not args.no_hygiene)

    if args.as_json:
        print(json.dumps([asdict(item) for item in findings], ensure_ascii=False, indent=2))
    elif findings:
        for item in findings:
            print(f'{item.code}\t{item.message}')
            for loc in item.evidence:
                print(f'  {loc}')
    else:
        print('No mechanical consistency warnings found.')

    return 1 if findings and args.fail_on_findings else 0


if __name__ == '__main__':
    raise SystemExit(main())
