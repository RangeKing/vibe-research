#!/usr/bin/env python3
"""Export only declared runtime files to a new vibe-research directory."""
from __future__ import annotations
import argparse
from pathlib import Path
import shutil
import tempfile
from quick_validate import runtime_files, validate


def export(root: Path, destination: Path) -> None:
    root = root.resolve()
    destination = destination.absolute()
    if destination.name != 'vibe-research':
        raise ValueError('destination directory must be named vibe-research')
    if destination.exists() or destination.is_symlink():
        raise ValueError('destination exists; export never overwrites an installation')
    errors = validate(root)
    if errors:
        raise ValueError('\n'.join(errors))
    files = runtime_files(root)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.vibe-export-', dir=destination.parent) as temporary:
        stage = Path(temporary) / 'vibe-research'
        stage.mkdir()
        for item in files:
            target = stage / item
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / item, target)
        errors = validate(stage)
        if errors:
            raise ValueError('\n'.join(errors))
        shutil.copytree(stage, destination)  # refuses an existing destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        export(args.root, args.destination)
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Export failed: {exc}\n')
    print(f'Exported runtime to {args.destination}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
