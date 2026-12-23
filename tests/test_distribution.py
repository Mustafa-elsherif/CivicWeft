import unittest
from pathlib import Path
from civic import WEB


class Distribution(unittest.TestCase):
    def test_allowlist(self):
        allowed={'index.html','style.css','app.mjs','chart.mjs','copy.mjs','query.mjs',
                 'retrieve.mjs','router.mjs','runs.json','evaluation.json','facts.json',
                 'router.json','policy.json','coverage.csv','catalog.json'}
        self.assertEqual({p.name for p in WEB.iterdir()},allowed)
        for f in WEB.iterdir():
            self.assertFalse(f.is_symlink())
            self.assertLess(f.stat().st_size,1_000_000)

    def test_browsing_boundary(self):
        index=(WEB/'index.html').read_text()
        self.assertIn("connect-src 'self'",index)
        self.assertIn("form-action 'none'",index)
        self.assertNotIn('http://',index)
