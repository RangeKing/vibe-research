#!/usr/bin/env python3
"""Check the installed runtime manifest, entry size and local resource links."""
from __future__ import annotations
import argparse
import ast
import json
from pathlib import Path, PurePosixPath
import re

LINK = re.compile(r'(?:roles|system|references|templates|profiles|scripts|agents)/[A-Za-z0-9_.\-/]+\.(?:md|py|json|yaml|tsv)')
RETIRED = {'generated_paper_score.py', 'goal_progress_check.py', 'grade_generated_paper_evals.py',
           'run_generated_paper_skill_evals.py', 'stage_generated_paper_review.py', 'high_impact_submission_gate.py',
           'target-journal-scorecard.md', 'reference-benchmark-scorecard.md', 'goal-progress-scoring.md',
           'generated-paper-evaluation.md', 'target_journal_scorecard.md', 'goal_progress_ledger.md',
           'generated_paper_eval_contract.json', 'generated_paper_eval_result.json', 'score_cap_card.md', 'score_caps.md'}


def runtime_files(root: Path) -> list[str]:
    manifest = json.loads((root / 'runtime-files.json').read_text(encoding='utf-8'))
    if manifest.get('schema_version') != '1.0' or not isinstance(manifest.get('files'), list):
        raise ValueError('invalid runtime manifest')
    result = manifest['files']
    if not all(isinstance(p, str) for p in result) or len(result) != len(set(result)):
        raise ValueError('runtime paths must be unique strings')
    for item in result:
        p = PurePosixPath(item)
        if (not item or not p.parts or p.is_absolute() or '..' in p.parts or '\\' in item or
                str(p) != item or p.name in RETIRED or p.parts[0] in {'evals', 'tests', 'docs', 'legacy'}):
            raise ValueError(f'unsafe or non-runtime path: {item}')
        path = root / item
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError(f'missing, escaping or symlink runtime file: {item}')
    required = {'SKILL.md', 'VERSION', 'runtime-files.json', 'roles/discuss.md', 'roles/assess.md',
                'references/manuscript-state.md', 'references/journal-comparison.md'}
    if not required.issubset(result):
        raise ValueError(f'missing required runtime entries: {sorted(required - set(result))}')
    return result


def validate(root: Path) -> list[str]:
    try:
        files = runtime_files(root)
    except (OSError, ValueError, AttributeError) as exc:
        return [str(exc)]
    errors: list[str] = []
    skill = (root / 'SKILL.md').read_text(encoding='utf-8')
    front = re.match(r'\A---\n(.*?)\n---\n', skill, re.S)
    if not front:
        errors.append('SKILL.md requires YAML frontmatter')
    else:
        fields = dict(re.findall(r'^(name|description): (.+)$', front.group(1), re.M))
        if fields.get('name') != 'vibe-research':
            errors.append('unexpected skill name')
        if not 1 <= len(fields.get('description', '')) <= 1024:
            errors.append('description must contain 1-1024 characters')
    if len(skill.encode('utf-8')) > 8000 or len(skill.splitlines()) > 150:
        errors.append('root exceeds the project entry budget (8000 bytes / 150 lines)')
    installed = set(files)
    for item in files:
        path = root / item
        text = path.read_text(encoding='utf-8')
        if path.suffix == '.md':
            for target in LINK.findall(text):
                if target not in installed:
                    errors.append(f'{item}: dependency is not in runtime: {target}')
        elif path.suffix == '.py':
            try:
                ast.parse(text, filename=item)
            except SyntaxError as exc:
                errors.append(f'{item}: {exc}')
        elif path.suffix == '.json':
            try:
                json.loads(text)
            except ValueError as exc:
                errors.append(f'{item}: {exc}')
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        parser.exit(2, '\n'.join(errors) + '\n')
    print('Runtime structure and local links pass; model behavior is not measured by this check.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
