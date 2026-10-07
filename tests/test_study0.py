from argparse import Namespace
import contextlib
import io
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
import adapters
import analyze_floor
import study0_floor


def call(sha, ref=True, error=None):
    return dict(record='call', band='short', prompt_id='p', sha256=sha,
                exact_match_to_ref=ref, error=error, first_divergent_token=-1 if ref else 0,
                latency_s=0.01)


def manifest(n):
    return dict(record='manifest', adapter='mock', n_per_prompt=n,
                prompts=[dict(id='p', band='short')])


class Study0Tests(unittest.TestCase):
    def test_zero_and_nonzero_mock_rates_are_reproducible(self):
        for rate in [0, 0.08, 1]:
            a, b = adapters.MockAdapter(rate, 7), adapters.MockAdapter(rate, 7)
            outputs = [a.complete('p') for _ in range(300)]
            self.assertEqual(outputs, [b.complete('p') for _ in range(300)])
            if rate == 0:
                self.assertEqual(len(set(outputs)), 1)
            if rate == 1:
                self.assertGreater(len(set(outputs)), 290)

    def test_invalid_mock_rates_and_local_hosted_fallback(self):
        for rate in [-0.1, 1.1, float('nan'), float('inf')]:
            with self.assertRaises(adapters.AdapterError):
                adapters.MockAdapter(rate)
        with mock.patch.dict('os.environ', {}, clear=True):
            with self.assertRaisesRegex(adapters.AdapterError, 'OPENAI_BASE_URL'):
                adapters.build('local', 'model')

    def test_reference_self_match_excluded_and_modal_outlier(self):
        rows = [call('outlier')] + [call('base', False)] * 9
        summary = analyze_floor.summarise(manifest(10), rows)
        prompt = summary['per_prompt'][0]
        self.assertEqual(prompt['reference_comparisons'], 9)
        self.assertEqual(prompt['exact_match_rate'], 0)
        self.assertEqual(prompt['modal_match_rate'], 0.9)
        self.assertAlmostEqual(summary['per_band'][0]['floor_divergence'], 0.1)

    def test_one_success_has_no_reference_comparison(self):
        row = analyze_floor.summarise(manifest(1), [call('a')])['per_prompt'][0]
        self.assertIsNone(row['exact_match_rate'])
        self.assertIsNone(row['ci95'])
        self.assertEqual(row['modal_match_rate'], 1)

    def test_error_only_data_do_not_claim_zero_uncertainty(self):
        summary = analyze_floor.summarise(manifest(1), [call('a', None, 'failed')])
        row = summary['per_band'][0]
        self.assertIsNone(row['floor_divergence'])
        self.assertIsNone(row['ci95'])
        self.assertEqual(row['errors'], 1)
        with contextlib.redirect_stdout(io.StringIO()):
            analyze_floor.render(summary)

    def test_bands_are_separate_and_incomplete_data_are_flagged(self):
        rows = [call('a'), dict(call('b'), band='long', prompt_id='other')]
        summary = analyze_floor.summarise(manifest(3), rows)
        self.assertEqual(len(summary['per_band']), 2)
        self.assertFalse(summary['complete'])

    def test_whitespace_normalization_and_word_divergence(self):
        self.assertEqual(study0_floor.norm(' a\n b  '), 'a b')
        self.assertEqual(study0_floor.first_divergence('a b', 'a c'), 1)
        self.assertEqual(study0_floor.first_divergence('a', 'a b'), 1)
        self.assertEqual(study0_floor.first_divergence('a b', 'a b'), -1)

    def test_wilson_boundaries(self):
        self.assertEqual(analyze_floor.wilson(0, 0), (None, None))
        lo, hi = analyze_floor.wilson(300, 300)
        self.assertTrue(0.98 < lo < hi <= 1)
        self.assertAlmostEqual(hi, 1)

    def test_cli_missing_empty_and_manifestless_input_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / 'input.jsonl'
            for content in [None, '', json.dumps(call('a'))+'\n', json.dumps(manifest(1))+'\n']:
                if content is not None:
                    p.write_text(content)
                result = subprocess.run([sys.executable, str(ROOT/'code/analyze_floor.py'), str(p)], capture_output=True)
                self.assertNotEqual(result.returncode, 0)

    def test_invalid_n_is_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / 'raw.jsonl'
            result = subprocess.run([sys.executable, str(ROOT/'code/study0_floor.py'), '--adapter', 'mock', '--n', '0', '--out', str(p)], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(p.exists())

    def test_manifest_records_parameters_and_hashes(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / 'raw.jsonl'
            result = subprocess.run([sys.executable, str(ROOT/'code/study0_floor.py'), '--adapter', 'mock', '--n', '300', '--mock-divergence', '0', '--seed', '7', '--out', str(p)], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            m, calls = analyze_floor.load(p)
            self.assertEqual(m['seed'], 7)
            self.assertEqual(m['mock_divergence'], 0)
            self.assertEqual(len(m['prompts']), 4)
            self.assertEqual(len(calls), 1200)
            self.assertTrue(analyze_floor.summarise(m, calls)['complete'])
            self.assertTrue(all(r['floor_divergence'] == 0 for r in analyze_floor.summarise(m, calls)['per_band']))

    def test_aborted_failed_call_is_preserved(self):
        fake = mock.Mock(label='fake-model')
        fake.complete.side_effect = adapters.AdapterError('failure')
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / 'raw.jsonl'
            args = Namespace(adapter='mock', model=None, mock_divergence=0, seed=0,
                             n=300, max_tokens=256, max_errors=0, sleep=0,
                             retry_sleep=0, band='short', out=str(p), note='', keep_text=False)
            with mock.patch.object(adapters, 'build', return_value=fake), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(study0_floor.run(args), 3)
            m, rows = analyze_floor.load(p)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]['error'], 'failure')
            self.assertFalse(analyze_floor.summarise(m, rows)['complete'])

    def test_transport_timeout_is_an_adapter_error(self):
        with mock.patch.dict('os.environ', {'OPENAI_API_KEY': 'test-only'}, clear=True):
            ad = adapters.OpenAICompatAdapter('test-model')
        with mock.patch.object(adapters.urllib.request, 'urlopen', side_effect=TimeoutError('timeout')):
            with self.assertRaises(adapters.AdapterError):
                ad.complete('test')

    def test_malformed_or_empty_provider_response_is_not_a_success(self):
        with mock.patch.dict('os.environ', {'OPENAI_API_KEY': 'test-only'}, clear=True):
            ad = adapters.OpenAICompatAdapter('test-model')
        for data in [b'not-json', b'{"choices": []}', b'{"choices":[{"message":{"content":""}}]}']:
            response = mock.MagicMock()
            response.__enter__.return_value.read.return_value = data
            with mock.patch.object(adapters.urllib.request, 'urlopen', return_value=response):
                with self.assertRaises(adapters.AdapterError):
                    ad.complete('test')

    def test_duplicate_manifest_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / 'raw.jsonl'
            p.write_text((json.dumps(manifest(1))+'\n')*2)
            with self.assertRaises(ValueError):
                analyze_floor.load(p)


if __name__ == '__main__':
    unittest.main()
