"""Offline tests for the reblob command line."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from reblob import cli


class OutputTests(TestCase):
    def run_cli(self, *args):
        output = StringIO()
        with patch('sys.argv', ['reblob', *args]), redirect_stdout(output):
            cli.main()
        return output.getvalue()

    @patch('reblob.cli.convert', return_value='hello')
    def test_stdout(self, convert):
        self.assertEqual(self.run_cli('https://example.org'), 'hello\n')
        self.assertEqual(self.run_cli('-o', '-', 'https://example.org'),
                         'hello\n')

    @patch('reblob.cli.convert', side_effect=lambda url: f'> café {url}')
    def test_file_matches_stdout(self, convert):
        urls = ['https://example.org/one', 'https://example.org/two']
        expected = self.run_cli(*urls)
        with TemporaryDirectory() as directory:
            path = Path(directory) / 'my post.md'
            for option in ('-o', '--output'):
                with self.subTest(option=option):
                    stdout = self.run_cli(*urls, option, str(path))
                    self.assertEqual(stdout, '')
                    actual = path.read_text(encoding='utf-8')
                    self.assertEqual(actual, expected)

    @patch('reblob.cli.convert', return_value='hello')
    def test_missing_directory(self, convert):
        with TemporaryDirectory() as directory:
            path = Path(directory) / 'missing' / 'post.md'
            with self.assertRaisesRegex(SystemExit, 'post.md'):
                self.run_cli('-o', str(path), 'https://example.org')

    @patch('reblob.cli.convert', side_effect=['first', ValueError('invalid')])
    def test_conversion_failure_preserves_existing_file(self, convert):
        with TemporaryDirectory() as directory:
            path = Path(directory) / 'post.md'
            path.write_text('original', encoding='utf-8')
            with self.assertRaises(ValueError):
                self.run_cli('-o', str(path), 'https://example.org/one',
                             'https://example.org/two')
            self.assertEqual(path.read_text(encoding='utf-8'), 'original')
