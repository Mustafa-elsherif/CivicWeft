"""Write the public coverage matrix and validate the snapshot shape."""
import csv
import sys
from . import COUNTRIES, INDICATORS, YEARS
from .store import lookup


def audit():
    for c in COUNTRIES:
        for m in INDICATORS:
            values = [lookup(c,m,y) for y in YEARS]
            missing = [v.year for v in values if v.value is None]
            valid = [v for v in values if v.value is not None]
            if any(not 0 <= v.value <= 100 for v in valid):
                raise ValueError('Invalid value')
            yield (c,m,len(valid),len(missing),valid[-1].year if valid else None,
                   ' '.join(map(str,missing)))


if __name__=='__main__':
    writer=csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['country','metric','observed','missing','latest','missing_years'])
    writer.writerows(audit())
