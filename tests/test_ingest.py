import unittest
from civic import INDICATORS, COUNTRIES, YEARS
from civic.ingest import validate, endpoint


class Quality(unittest.TestCase):
    def setUp(self):
        self.code = INDICATORS['water']['id']
        self.rows = [dict(countryiso3code=c, date=str(y), value=None,
                          indicator={'id':self.code}) for c in COUNTRIES for y in YEARS]

    def test_only_catalogued_endpoints(self):
        with self.assertRaises(ValueError):
            endpoint('other')

    def test_null_differs_from_zero(self):
        self.rows[0]['value']=0
        self.assertEqual(validate(self.code,self.rows)['EGY'][:2],[0,None])

    def test_data_integrity(self):
        for rows in (self.rows[1:],self.rows+self.rows[:1]):
            with self.assertRaises(ValueError):
                validate(self.code,rows)
        for invalid in (True,-1,101,float('nan'),'1'):
            self.rows[0]['value']=invalid
            with self.assertRaises(ValueError):
                validate(self.code,self.rows)
