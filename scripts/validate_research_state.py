#!/usr/bin/env python3
"""Validate a non-scoring research-state record; never judge scientific truth."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path
from typing import Any

STATES = {'supported', 'action_needed', 'unknown', 'not_applicable', 'resolved'}
SURFACES = {'metadata', 'text', 'figure', 'caption', 'table', 'methods', 'supplement', 'data', 'code'}
BASES = {'scientific_standard', 'official_requirement', 'peer_observation', 'inference'}


def load_json(path: Path) -> Any:
    """Reject ambiguous duplicate keys and non-finite JSON numbers."""
    def pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in items:
            if key in result:
                raise ValueError(f'duplicate JSON key: {key}')
            result[key] = value
        return result

    def invalid_number(value: str) -> None:
        raise ValueError(f'non-finite JSON number: {value}')

    if path.stat().st_size > 8 * 1024 * 1024:
        raise ValueError('state file exceeds 8 MiB')
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=pairs,
                      parse_constant=invalid_number)


def validate(record: Any) -> list[str]:
    """Return structural errors. Evidence locators are declarations, not proof."""
    errors: list[str] = []

    def obj(value: Any, where: str, allowed: set[str]) -> dict[str, Any]:
        if not isinstance(value, dict):
            errors.append(f'{where}: expected object')
            return {}
        for key in value.keys() - allowed:
            errors.append(f'{where}: unsupported field {key!r}')
        return value

    def text(value: Any, where: str) -> bool:
        ok = isinstance(value, str) and bool(value.strip())
        if not ok:
            errors.append(f'{where}: expected non-empty string')
        return ok

    def sequence(value: Any, where: str) -> list[Any]:
        if not isinstance(value, list):
            errors.append(f'{where}: expected array')
            return []
        return value

    def choice(value: Any, allowed: set[str], where: str) -> None:
        if not isinstance(value, str) or value not in allowed:
            errors.append(f'{where}: expected one of {sorted(allowed)}')

    root = obj(record, 'state', {'schema_version', 'manuscript', 'scope', 'sources', 'findings', 'decisions'})
    if root.get('schema_version') != '1.0':
        errors.append('schema_version: expected 1.0')
    manuscript = obj(root.get('manuscript'), 'manuscript', {'id', 'revision', 'target_journal', 'content_type'})
    for field in ('id', 'revision'):
        text(manuscript.get(field), f'manuscript.{field}')
    for field in ('target_journal', 'content_type'):
        if field in manuscript and manuscript[field] is not None:
            text(manuscript[field], f'manuscript.{field}')
    scope = sequence(root.get('scope'), 'scope')
    if not scope:
        errors.append('scope: declare at least one inspected/attempted dimension')
    for item in scope:
        text(item, 'scope item')

    sources: dict[str, dict[str, Any]] = {}
    for i, raw in enumerate(sequence(root.get('sources'), 'sources')):
        where = f'sources[{i}]'
        source = obj(raw, where, {'id', 'kind', 'locator', 'access', 'inspected_surfaces',
                                  'journal', 'content_type', 'publication_status', 'publication_date'})
        sid = source.get('id')
        if text(sid, where + '.id'):
            if sid in sources:
                errors.append(f'{where}: duplicate source ID {sid}')
        text(source.get('locator'), where + '.locator')
        choice(source.get('kind'), {'candidate', 'peer', 'official', 'context'}, where + '.kind')
        choice(source.get('access'), {'full', 'partial', 'unavailable'}, where + '.access')
        surfaces = sequence(source.get('inspected_surfaces'), where + '.inspected_surfaces')
        for surface in surfaces:
            choice(surface, SURFACES, where + '.surface')
        if isinstance(sid, str) and sid.strip():
            sources[sid] = {**source, 'inspected_surfaces': surfaces}
        if source.get('access') == 'unavailable' and surfaces:
            errors.append(f'{where}: unavailable source cannot have inspected surfaces')
        if source.get('kind') == 'peer':
            for field in ('journal', 'content_type', 'publication_date'):
                text(source.get(field), where + '.' + field)
            choice(source.get('publication_status'), {'published', 'preprint', 'unverified'}, where + '.publication_status')

    def citations(value: Any, where: str) -> list[dict[str, Any]]:
        used: list[dict[str, Any]] = []
        for j, raw in enumerate(sequence(value, where)):
            item = obj(raw, f'{where}[{j}]', {'source_id', 'locator', 'surface'})
            sid = item.get('source_id')
            text(sid, f'{where}[{j}].source_id')
            text(item.get('locator'), f'{where}[{j}].locator')
            choice(item.get('surface'), SURFACES, f'{where}[{j}].surface')
            source = sources.get(sid) if isinstance(sid, str) else None
            if source is None:
                errors.append(f'{where}[{j}]: unknown source ID')
            elif (source.get('access') == 'unavailable' or
                  item.get('surface') not in source.get('inspected_surfaces', [])):
                errors.append(f'{where}[{j}]: cited surface was not inspected')
            else:
                used.append(source)
        return used

    finding_ids: set[str] = set()
    for i, raw in enumerate(sequence(root.get('findings'), 'findings')):
        where = f'findings[{i}]'
        finding = obj(raw, where, {'id', 'dimension', 'state', 'severity', 'basis', 'observation',
                                   'evidence', 'action', 'acceptance_check', 'applicability', 'verification'})
        fid = finding.get('id')
        if text(fid, where + '.id'):
            if fid in finding_ids:
                errors.append(f'{where}: duplicate finding ID {fid}')
            finding_ids.add(fid)
        for field in ('dimension', 'observation'):
            text(finding.get(field), where + '.' + field)
        if isinstance(finding.get('dimension'), str) and finding['dimension'] not in scope:
            errors.append(f'{where}: dimension is outside declared scope')
        state = finding.get('state')
        choice(state, STATES, where + '.state')
        choice(finding.get('severity'), {'none', 'minor', 'major', 'critical'}, where + '.severity')
        choice(finding.get('basis'), BASES, where + '.basis')
        used = citations(finding.get('evidence'), where + '.evidence')
        if state in ('supported', 'action_needed', 'resolved') and not any(s.get('kind') == 'candidate' for s in used):
            errors.append(f'{where}: substantive finding needs candidate evidence')
        if state in ('unknown', 'not_applicable', 'supported') and finding.get('severity') != 'none':
            errors.append(f'{where}: this state cannot assert defect severity')
        if state == 'action_needed' and finding.get('severity') == 'none':
            errors.append(f'{where}: action_needed requires issue severity')
        if state in ('action_needed', 'resolved'):
            for field in ('action', 'acceptance_check'):
                text(finding.get(field), where + '.' + field)
        if finding.get('basis') == 'official_requirement' and not any(s.get('kind') == 'official' for s in used):
            errors.append(f'{where}: official requirement needs an inspected official source')
        if finding.get('basis') == 'peer_observation':
            text(finding.get('applicability'), where + '.applicability')
            if not any(s.get('kind') == 'peer' and s.get('publication_status') == 'published' for s in used):
                errors.append(f'{where}: peer observation needs an inspected published peer')
        if state == 'resolved':
            check = obj(finding.get('verification'), where + '.verification', {'revision', 'checked_at', 'evidence'})
            if check.get('revision') != manuscript.get('revision'):
                errors.append(f'{where}: closure was not verified on current manuscript revision')
            try:
                date.fromisoformat(check.get('checked_at', ''))
            except (ValueError, TypeError):
                errors.append(f'{where}: checked_at must be YYYY-MM-DD')
            checked = citations(check.get('evidence'), where + '.verification.evidence')
            if not any(s.get('kind') == 'candidate' for s in checked):
                errors.append(f'{where}: closure needs new candidate verification evidence')
        elif 'verification' in finding:
            errors.append(f'{where}: verification is reserved for resolved findings')

    decision_ids: set[str] = set()
    for i, raw in enumerate(sequence(root.get('decisions'), 'decisions')):
        where = f'decisions[{i}]'
        decision = obj(raw, where, {'id', 'question', 'state', 'choice', 'provenance', 'affects'})
        did = decision.get('id')
        if text(did, where + '.id'):
            if did in decision_ids:
                errors.append(f'{where}: duplicate decision ID {did}')
            decision_ids.add(did)
        text(decision.get('question'), where + '.question')
        choice(decision.get('state'), {'open', 'confirmed', 'delegated', 'deferred', 'superseded'}, where + '.state')
        if decision.get('state') in ('confirmed', 'delegated'):
            text(decision.get('choice'), where + '.choice')
            text(decision.get('provenance'), where + '.provenance')
        for fid in sequence(decision.get('affects'), where + '.affects'):
            if not isinstance(fid, str) or fid not in finding_ids:
                errors.append(f'{where}: affects references unknown finding')
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('state', type=Path)
    args = parser.parse_args()
    try:
        record = load_json(args.state)
        errors = validate(record)
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Invalid state: {exc}\n')
    if errors:
        parser.exit(2, '\n'.join(errors) + '\n')
    print(json.dumps({'structurally_valid': True,
                      'revision': record['manuscript']['revision'],
                      'findings_by_state': dict(Counter(f['state'] for f in record['findings'])),
                      'limitation': 'Structure only; source truth and scientific quality are not validated.'},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
