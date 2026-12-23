import json
import unittest
from civic import WEB
from civic.agent import ask
from civic.brief import variants
from civic.model import REVISION


class ModelReplay(unittest.TestCase):
    def test_grounding(self):
        replay=json.loads((WEB/'runs.json').read_text())
        self.assertEqual(replay['revision'],REVISION)
        self.assertEqual(len(replay['cases']),8)
        for row in replay['cases']:
            evidence=ask(row['question'])
            self.assertEqual(evidence,row['report'])
            result=row['result']
            if evidence['status']=='observed':
                self.assertIn(result['text'],variants(evidence,row['lang']))
                self.assertGreater(result['generated_tokens'],0)
            else:
                self.assertIsNone(result['text'])
