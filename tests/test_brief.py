import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from civic.agent import ask
from civic.brief import variants
from civic.decoder import Decoder
from civic.model import verify


class Guardrails(unittest.TestCase):
    def test_bad_model(self):
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/'fake.gguf'
            p.write_bytes(b'GGUF')
            with self.assertRaises(ValueError):
                verify(p)

    def test_modified_cell(self):
        r=ask('internet use Egypt 2024')
        r['evidence'][0]['value']=100
        with self.assertRaises(ValueError):
            variants(r)

    def test_modified_delta(self):
        r=ask('internet use Egypt 2024 and 2020')
        r['delta_pp']=123
        with self.assertRaises(ValueError):
            variants(r)

    def test_abstain_without_generation(self):
        uninitialized=object.__new__(Decoder)
        for q in ['Tunisia internet use 2022','football']:
            self.assertIsNone(uninitialized.generate(ask(q))['text'])

    def test_no_unsupported_trend(self):
        for text in variants(ask('Egypt internet usage 2024')):
            self.assertIn('74.65% [1]',text)
            self.assertNotIn('increase',text)
