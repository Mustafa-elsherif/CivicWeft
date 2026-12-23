import unittest
from civic import YEARS, COUNTRIES, INDICATORS
from civic.audit import audit
from civic.compare import comparison, latest_common
from civic.store import lookup


class Facts(unittest.TestCase):
    def test_ids(self):
        ids={lookup(c,m,y).evidence()['id'] for c in COUNTRIES for m in INDICATORS for y in YEARS}
        self.assertEqual(len(ids),960)
        self.assertEqual(sum(r[2] for r in audit()),940)

    def test_gap_direction(self):
        a,b=[comparison(p,'internet',[2024])['delta_pp'] for p in (['EGY','JOR'],['JOR','EGY'])]
        self.assertEqual(a,-b)
        self.assertEqual(comparison(['EGY'],'internet',[2024,2023])['delta_pp'],.64)

    def test_null_never_substituted(self):
        self.assertEqual(comparison(['TUN'],'internet',[2022])['status'],'missing')
        y=latest_common(['EGY','SDN'],'internet')
        self.assertTrue(all(lookup(c,'internet',y).value is not None for c in ('EGY','SDN')))

    def test_reject_ambiguous_dimensions(self):
        for countries,years in [([],[]),(['EGY','KEN'],[2011,2012]),(['EGY'],[2025]),(['EGY'],[2020]*2)]:
            with self.assertRaises(ValueError):
                comparison(countries,'water',years)
