import json
import unittest
from civic import WEB,ROOT
from civic.evaluate import evaluate
from civic.challenge import check


class Replay(unittest.TestCase):
    def test_report(self):
        self.assertEqual(evaluate(),json.loads((WEB/'evaluation.json').read_text()))

    def test_challenge_regression(self):
        rows=list(check())
        self.assertEqual(rows,json.loads((ROOT/'data/after_scope.json').read_text()))
        self.assertFalse([r for r in rows if r['accepted']!=r['expected']])
