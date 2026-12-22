import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = json.loads((ROOT / 'questions' / 'questions.json').read_text())['scored']


def score_file(payload):
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / 'response.json'
        source.write_text(json.dumps(payload))
        return subprocess.run(
            [sys.executable, str(ROOT / 'scoring.py'), str(source)],
            cwd=directory, capture_output=True, text=True,
        )


class ScoringCliTest(unittest.TestCase):
    def setUp(self):
        self.flat = {
            q['id']: int(q['section'] != 'penalty')
            for q in QUESTIONS if q['section'] != 'recorded only'
        }
        self.response = {
            'model': 'jev-1.14.0',
            'answers': {
                key: {'type': 'noul', 'noul': value, 'stats': {}}
                for key, value in self.flat.items()
            },
        }

    def test_export_and_flat_inputs_agree(self):
        self.response['answers']['extra_check'] = {'type': 'choice', 'choice': 'extra'}
        flat = score_file(self.flat)
        exported = score_file(self.response)
        self.assertEqual(flat.returncode, 0, flat.stderr)
        self.assertEqual(exported.returncode, 0, exported.stderr)
        self.assertIn('profile score 100.0 of 100', flat.stdout)
        self.assertEqual(exported.stdout, flat.stdout)

    def test_partial_flat_input_still_works(self):
        result = score_file({'builds_now': 1})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('profile score 2.5 of 100', result.stdout)

    def test_invalid_export_does_not_print_a_score(self):
        answers = self.response['answers']
        for bad in (None, {'type': 'choice', 'noul': 0.5},
                    {'type': 'noul', 'noul': True}, {'type': 'noul', 'noul': '0.5'},
                    {'type': 'noul', 'noul': -0.1}, {'type': 'noul', 'noul': 1.1},
                    {'type': 'noul', 'noul': float('nan')},
                    {'type': 'noul', 'noul': float('inf')}):
            with self.subTest(bad=bad):
                if bad is None:
                    answers.pop('builds_now')
                else:
                    answers['builds_now'] = bad
                result = score_file(self.response)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('builds_now', result.stderr)
                self.assertEqual(result.stdout, '')

    def test_invalid_envelope(self):
        for bad in ([], {'model': 'jev-1.14.0'}, {'answers': []}):
            with self.subTest(bad=bad):
                result = score_file(bad)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('Cannot score input', result.stderr)
                self.assertEqual(result.stdout, '')
