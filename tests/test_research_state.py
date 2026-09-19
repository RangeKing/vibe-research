from __future__ import annotations
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from validate_research_state import load_json, validate


def sample():
    return {
        'schema_version': '1.0', 'manuscript': {'id': 'synthetic', 'revision': 'r2'},
        'scope': ['claims'],
        'sources': [{'id': 'm', 'kind': 'candidate', 'locator': 'synthetic manuscript r2',
                     'access': 'full', 'inspected_surfaces': ['text', 'methods']}],
        'findings': [{'id': 'F1', 'dimension': 'claims', 'state': 'action_needed', 'severity': 'major',
                      'basis': 'scientific_standard', 'observation': 'Synthetic case: a convenience sample is called population prevalence.',
                      'evidence': [{'source_id': 'm', 'locator': 'Methods paragraph 2', 'surface': 'methods'}],
                      'action': 'Limit the estimand or establish a defensible sampling basis.',
                      'acceptance_check': 'Abstract and Methods use the supported population/denominator.'}],
        'decisions': []}


class ResearchStateTests(unittest.TestCase):
    def test_valid_state_and_no_mutation(self):
        record = sample(); before = deepcopy(record)
        self.assertEqual(validate(record), [])
        self.assertEqual(record, before)

    def test_example_is_valid_unknown_not_a_positive_assessment(self):
        record = load_json(ROOT / 'templates/research_state.example.json')
        self.assertEqual(validate(record), [])
        self.assertEqual(record['findings'][0]['state'], 'unknown')

    def test_legacy_score_is_rejected(self):
        record = sample(); record['overall_score'] = 95
        self.assertTrue(any('unsupported field' in e for e in validate(record)))

    def test_scientific_numbers_are_preserved(self):
        record = sample()
        record['findings'][0]['observation'] = '12.4%; 95% CI 8.1–16.7%; n=428; clinical score=12.'
        before = deepcopy(record)
        self.assertEqual(validate(record), [])
        self.assertEqual(record, before)

    def test_action_needs_evidence(self):
        record = sample(); record['findings'][0]['evidence'] = []
        self.assertTrue(any('candidate evidence' in e for e in validate(record)))

    def test_action_needs_acceptance_check(self):
        record = sample(); record['findings'][0]['acceptance_check'] = ''
        self.assertTrue(validate(record))

    def test_unknown_is_not_a_proven_defect(self):
        record = sample(); record['findings'][0]['state'] = 'unknown'
        self.assertTrue(any('severity' in e for e in validate(record)))
        record['findings'][0]['severity'] = 'none'
        self.assertEqual(validate(record), [])

    def test_cannot_claim_an_uninspected_figure(self):
        record = sample(); record['findings'][0]['evidence'][0]['surface'] = 'figure'
        self.assertTrue(any('not inspected' in e for e in validate(record)))

    def test_unavailable_source_cannot_be_inspected(self):
        record = sample(); record['sources'][0]['access'] = 'unavailable'
        self.assertTrue(any('unavailable' in e for e in validate(record)))

    def test_missing_source_id(self):
        record = sample(); record['findings'][0]['evidence'][0]['source_id'] = 'missing'
        self.assertTrue(any('unknown source' in e for e in validate(record)))

    def test_official_criterion_requires_official_source(self):
        record = sample(); record['findings'][0]['basis'] = 'official_requirement'
        self.assertTrue(any('official source' in e for e in validate(record)))

    def test_peer_comparison_needs_published_inspected_peer_and_applicability(self):
        record = sample(); finding = record['findings'][0]
        finding['basis'] = 'peer_observation'
        self.assertTrue(validate(record))
        record['sources'].append({'id': 'p', 'kind': 'peer', 'locator': 'synthetic peer', 'access': 'partial',
                                   'inspected_surfaces': ['methods'], 'journal': 'Example journal',
                                   'content_type': 'Article', 'publication_status': 'published', 'publication_date': '2025-01-01'})
        finding['evidence'].append({'source_id': 'p', 'locator': 'Methods paragraph 3', 'surface': 'methods'})
        finding['applicability'] = 'Both estimate population prevalence from sampled participants.'
        self.assertEqual(validate(record), [])
        record['sources'][-1]['publication_status'] = 'preprint'
        self.assertTrue(any('published peer' in e for e in validate(record)))

    def test_resolved_needs_fresh_evidence_and_revision(self):
        record = sample(); finding = record['findings'][0]; finding['state'] = 'resolved'
        self.assertTrue(validate(record))
        finding['verification'] = {'revision': 'r1', 'checked_at': '2026-09-19', 'evidence': deepcopy(finding['evidence'])}
        self.assertTrue(any('current manuscript revision' in e for e in validate(record)))
        finding['verification']['revision'] = 'r2'
        self.assertEqual(validate(record), [])
        finding['verification']['evidence'] = []
        self.assertTrue(any('verification evidence' in e for e in validate(record)))

    def test_duplicate_ids(self):
        for key in ('sources', 'findings'):
            with self.subTest(key=key):
                record = sample(); record[key].append(deepcopy(record[key][0]))
                self.assertTrue(any('duplicate' in e for e in validate(record)))

    def test_decision_requires_actual_author_provenance(self):
        record = sample()
        record['decisions'] = [{'id': 'D1', 'question': 'Which estimand governs?', 'state': 'confirmed',
                                'choice': 'Volunteer-sample association', 'affects': ['F1']}]
        self.assertTrue(any('provenance' in e for e in validate(record)))
        record['decisions'][0]['provenance'] = 'Synthetic test user turn 2'
        self.assertEqual(validate(record), [])

    def test_unknown_decision_dependency(self):
        record = sample()
        record['decisions'] = [{'id': 'D1', 'question': 'Which figure?', 'state': 'open', 'affects': ['F99']}]
        self.assertTrue(any('unknown finding' in e for e in validate(record)))

    def test_malformed_structures_return_errors(self):
        for value in (None, [], 'bad', 1):
            with self.subTest(value=value):
                self.assertTrue(validate(value))
        for key in ('sources', 'findings', 'decisions', 'scope'):
            record = sample(); record[key] = 1
            self.assertTrue(validate(record))
        record = sample(); record['sources'][0]['inspected_surfaces'] = 1
        self.assertTrue(validate(record))

    def test_duplicate_json_keys_and_nonfinite_values_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'state.json'
            for content in ('{"x":1,"x":2}', '{"x":NaN}'):
                path.write_text(content)
                with self.assertRaises(ValueError):
                    load_json(path)

    def test_cli_is_read_only_and_does_not_output_a_score(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'state.json'; path.write_text(json.dumps(sample()))
            before = path.read_bytes()
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_research_state.py'), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(json.loads(result.stdout)['structurally_valid'])
            self.assertNotIn('overall_score', result.stdout)
            self.assertEqual(path.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
