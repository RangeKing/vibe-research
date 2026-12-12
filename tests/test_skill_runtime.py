from __future__ import annotations
from collections import deque
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from quick_validate import LINK, validate, runtime_files
from export_skill import export


def minimal_runtime(root: Path):
    contents = {
        'SKILL.md': '---\nname: vibe-research\ndescription: Research manuscript test fixture.\n---\n# Test\n',
        'VERSION': '0.7.0\n', 'roles/discuss.md': '# Discuss\n', 'roles/assess.md': '# Assess\n',
        'references/manuscript-state.md': '# State\n', 'references/journal-comparison.md': '# Compare\n'}
    for name, text in contents.items():
        path = root / name; path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text)
    (root / 'runtime-files.json').write_text(json.dumps({'schema_version': '1.0', 'files': sorted([*contents, 'runtime-files.json'])}))


class RuntimeTests(unittest.TestCase):
    def test_minimal_runtime(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); minimal_runtime(root)
            self.assertEqual(validate(root), [])

    def test_missing_dependency_detected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); minimal_runtime(root)
            (root / 'roles/discuss.md').write_text('Read `references/missing.md`.')
            self.assertTrue(any('dependency' in e for e in validate(root)))

    def test_retired_source_is_excluded_from_export(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); root = base / 'source'; root.mkdir(); minimal_runtime(root)
            (root / 'old_scorecard.md').write_text('historical source only')
            destination = base / 'out/vibe-research'
            export(root, destination)
            self.assertFalse((destination / 'old_scorecard.md').exists())
            self.assertEqual(validate(destination), [])
            self.assertTrue((root / 'old_scorecard.md').exists())

    def test_export_refuses_existing_destination(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory); root = base / 'source'; root.mkdir(); minimal_runtime(root)
            destination = base / 'vibe-research'; destination.mkdir(); (destination / 'mine.txt').write_text('keep')
            with self.assertRaises(ValueError): export(root, destination)
            self.assertEqual((destination / 'mine.txt').read_text(), 'keep')

    def test_rejects_escape_duplicate_and_retired_runtime_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); minimal_runtime(root)
            path = root / 'runtime-files.json'; original = json.loads(path.read_text())
            for addition in ('', '.', '../secret', '/etc/passwd', 'scripts/generated_paper_score.py', 'SKILL.md'):
                data = json.loads(json.dumps(original)); data['files'].append(addition); path.write_text(json.dumps(data))
                self.assertTrue(validate(root), addition)

    def test_root_budget(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); minimal_runtime(root)
            with (root / 'SKILL.md').open('a') as handle: handle.write('x' * 8001)
            self.assertTrue(any('budget' in e for e in validate(root)))

    def test_eval_contract_has_unique_ids_and_real_routes(self):
        data = json.loads((ROOT / 'evals/evals.json').read_text())
        ids = [c['id'] for c in data['evals']]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 35)
        for case in data['evals']:
            self.assertTrue(case['expectations'])
            self.assertTrue(case['expected_output'])
            if case['expected_route'] != 'none':
                self.assertTrue((ROOT / 'roles' / (case['expected_route'] + '.md')).is_file())
        self.assertTrue(any(c.get('follow_up_turns') for c in data['evals']))

    def test_discussion_is_a_positive_trigger_with_a_clear_task_negative_control(self):
        data = json.loads((ROOT / 'evals/evals.json').read_text())
        by_id = {case['id']: case for case in data['evals']}
        self.assertEqual(by_id[26]['expected_route'], 'discuss')
        self.assertEqual(by_id[27]['expected_route'], 'discuss')
        self.assertEqual(by_id[25]['expected_route'], 'polish')
        self.assertEqual(by_id[29]['expected_route'], 'figure')

    def test_no_orphan_runtime_markdown_files(self):
        files = set(runtime_files(ROOT))
        visited = {'SKILL.md'}
        queue = deque(['SKILL.md'])
        while queue:
            current = queue.popleft()
            text = (ROOT / current).read_text(encoding='utf-8')
            for target in LINK.findall(text):
                if target in files and target not in visited:
                    visited.add(target)
                    if target.endswith('.md'):
                        queue.append(target)
        expected_md = {
            f for f in files
            if f.endswith('.md') and f.split('/')[0] in {'roles', 'system', 'references', 'profiles'}
        }
        self.assertEqual(sorted(expected_md - visited), [])

    def test_real_repo_validates_and_exports_cleanly(self):
        self.assertEqual(validate(ROOT), [])
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / 'vibe-research'
            export(ROOT, destination)
            self.assertEqual(validate(destination), [])
            self.assertTrue((destination / 'scripts/manuscript_consistency_check.py').is_file())
            self.assertTrue((destination / 'references/reviewer-response.md').is_file())
            self.assertFalse((destination / 'evals').exists())
            self.assertFalse((destination / 'tests').exists())


if __name__ == '__main__':
    unittest.main()
