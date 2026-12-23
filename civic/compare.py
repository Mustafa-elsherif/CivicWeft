"""Arithmetic over like-for-like national population shares."""
from .store import lookup
from . import YEARS


def comparison(countries,metric,years):
    if len(countries) not in [1,2] or len(years) not in [1,2] or len(countries)*len(years)>2:
        raise ValueError('Compare two countries or two years, not both')
    if len(set(countries))!=len(countries) or len(set(years))!=len(years):
        raise ValueError('Duplicate key')
    points=[lookup(c,metric,y) for c in countries for y in sorted(years)]
    report={'evidence':[x.evidence() for x in points], 'delta_pp':None}
    if any(x.value is None for x in points):
        report['status']='missing'
    else:
        report['status']='observed'
        if len(points)==2:
            report['delta_pp']=round(points[1].value-points[0].value,2)
    return report


def latest_common(countries,metric):
    if not 1<=len(countries)<=2:
        raise ValueError('Expected one or two countries')
    return next((y for y in reversed(YEARS) if all(lookup(c,metric,y).value is not None for c in countries)),None)
