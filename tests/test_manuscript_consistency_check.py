from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from manuscript_consistency_check import DEFAULT_TERM_GROUPS, run_checks


class ManuscriptConsistencyTests(unittest.TestCase):
    def _write(self, directory: Path, name: str, content: str) -> Path:
        path = directory / name
        path.write_text(content, encoding='utf-8')
        return path

    def test_clean_manuscript_reports_no_warnings(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self._write(
                Path(tmp),
                'manuscript.md',
                'In this study we sampled 12 plots (mean 8.26 ± 0.42 SD, 95% confidence interval '
                '7.98–8.54) using 35 mm cores over 1.5 s. See https://doi.org/10.1038/s41586-025-00001-1.\n',
            )
            self.assertEqual(run_checks([p], DEFAULT_TERM_GROUPS), [])

    def test_detects_term_precision_and_unit_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            a = self._write(
                base,
                'abstract.md',
                'This study shows a gain of 12.4% (SD = 1.2) across 35 mm cores weighing 500 mg in 1500 ms.\n',
            )
            b = self._write(
                base,
                'results.md',
                'In this paper the gain was 12.40% (Std = 1.2) for 3.5 cm cores weighing 0.5 g in 1.5 s.\n',
            )
            findings = run_checks([a, b], DEFAULT_TERM_GROUPS)
            codes = [f.code for f in findings]
            self.assertEqual(codes.count('TERM_DRIFT'), 2)
            self.assertEqual(codes.count('PRECISION_DRIFT'), 1)
            self.assertEqual(codes.count('UNIT_DRIFT'), 3)

    def test_case_sensitivity_keeps_millimolar_separate_from_millimetre(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self._write(
                Path(tmp),
                'methods.tex',
                'Buffer contained 35 mM NaCl in a 3.5 cm tube.\n'
                '% 35 mm in comment should be ignored\n',
            )
            findings = run_checks([p], DEFAULT_TERM_GROUPS)
            self.assertEqual([f for f in findings if f.code == 'UNIT_DRIFT'], [])

    def test_ignores_code_fences_dates_and_urls(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self._write(
                Path(tmp),
                'notes.md',
                'Observed value was 12.40 on 2026-12-11 (https://example.org/v12.4).\n'
                '```python\n'
                '# this paper uses 12.4 and 35 mm and 3.5 cm\n'
                '```\n',
            )
            self.assertEqual(run_checks([p], DEFAULT_TERM_GROUPS), [])

    def test_cli_custom_term_group_json_and_fail_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self._write(
                Path(tmp),
                'draft.md',
                'GraphNet outperformed baselines, and Graph Net remained stable.\n',
            )
            cmd = [
                sys.executable,
                str(ROOT / 'scripts/manuscript_consistency_check.py'),
                str(p),
                '--no-defaults',
                '--term-group',
                'model=GraphNet|Graph Net',
                '--json',
                '--fail-on-findings',
            ]
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            payload = json.loads(result.stdout)
            self.assertEqual(len(payload), 1)
            self.assertEqual(payload[0]['code'], 'TERM_DRIFT')
            self.assertIn('model', payload[0]['message'])

    def test_detects_submission_hygiene_smells_and_respects_no_hygiene_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = self._write(
                Path(tmp),
                'supplement.md',
                'See Source Data Table D11 and screening_units.parquet (mapped in data_dictionary.json). '
                'Its checksum matches the published record, and we use a zero-based vector index in decisions.npz. '
                'Embedded figure bytes in the Word documents are checked against exported masters.\n',
            )
            findings = run_checks([p], {})
            codes = {f.code for f in findings}
            self.assertIn('PSEUDO_SOURCE_DATA', codes)
            self.assertIn('REPO_ARTIFACT_LEAK', codes)
            self.assertIn('AUDIT_LOG_SMELL', codes)
            self.assertEqual(run_checks([p], {}, include_hygiene=False), [])

    def test_docx_accepted_display_skips_deleted_tracked_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            docx_path = Path(tmp) / 'tracked.docx'
            document_xml = (
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                '<w:body>'
                '<w:p><w:r><w:t>This study reports 54.81 GWac.</w:t></w:r>'
                '<w:del><w:r><w:delText>This paper reported 54.810 GWac in Source Data Table D2.</w:delText></w:r></w:del>'
                '</w:p>'
                '<w:p><w:r><w:t>See Source Data Table D8 for details.</w:t></w:r></w:p>'
                '</w:body></w:document>'
            )
            with zipfile.ZipFile(docx_path, 'w') as zf:
                zf.writestr('word/document.xml', document_xml)
            findings = run_checks([docx_path], DEFAULT_TERM_GROUPS)
            codes = [f.code for f in findings]
            self.assertNotIn('TERM_DRIFT', codes)
            self.assertNotIn('PRECISION_DRIFT', codes)
            self.assertEqual(codes, ['PSEUDO_SOURCE_DATA'])
            self.assertTrue(findings[0].evidence[0].endswith(':2: Source Data Table D8'))


if __name__ == '__main__':
    unittest.main()
