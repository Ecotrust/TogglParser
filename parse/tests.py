import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class StandaloneParserTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.report = Path(folder.name) / 'work.week.csv'
        self.report.write_text(
            'Client,Task,Start date,Duration\n'
            'River 101:22,,2025-04-08,00:30:00\n'
            'River 101:22,,2025-04-08,01:00:00\n'
            'River 101:22,33,2025-04-10,02:00:00\n',
            encoding='utf-8',
        )

    def run_parser(self, *args):
        # -S skips site-packages, even on a machine with Django installed.
        subprocess.run(
            [sys.executable, '-S', '-m', 'parse', str(self.report), *args],
            cwd=str(Path(__file__).resolve().parent.parent),
            check=True,
        )

    def test_default_output_and_totals_without_django(self):
        self.run_parser()
        with self.report.with_suffix('.out.csv').open(newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([row['Task'] for row in rows], ['22', '33', '-------'])
        self.assertEqual(rows[0]['2025-04-08'], '1.5')
        self.assertEqual(rows[1]['2025-04-10'], '2.0')
        self.assertEqual(float(rows[-1]['2025-04-09']), 0)
        self.assertEqual(rows[-1]['Total'], '3.5')

    def test_explicit_output_path(self):
        target = self.report.parent / 'custom report.csv'
        self.run_parser(str(target))
        self.assertTrue(target.is_file())
        self.assertFalse(self.report.with_suffix('.out.csv').exists())
