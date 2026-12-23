import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from package_tools import build


class ToolsArchive(unittest.TestCase):
    def test_reproducible_and_standalone(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = build(root)
            self.assertEqual(path.read_bytes(), build(root / 'second').read_bytes())
            with ZipFile(path) as archive:
                self.assertIsNone(archive.testzip())
                self.assertLess(path.stat().st_size, 500_000)
                archive.extractall(root)
            project = root / 'CivicWeft'
            result = subprocess.check_output(
                [sys.executable, '-E', '-S', '-m', 'civic', 'Egypt and Kenya electricity 2020'],
                cwd=project, encoding='utf8')
            self.assertEqual(json.loads(result)['delta_pp'], -28.5)
            self.assertIn('mcp==', (project / 'requirements.txt').read_text())
            subprocess.run([sys.executable, '-E', '-c', 'import server'], cwd=project, check=True)
