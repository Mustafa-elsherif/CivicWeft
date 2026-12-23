"""Descriptive change metrics. Never interpolate across gaps."""
from . import YEARS
from .store import lookup


def trend(country,metric,start=2010,end=2024):
    if type(start)!=int or type(end)!=int or start not in YEARS or end not in YEARS or start>=end:
        raise ValueError('Use an increasing 2010–2024 range')
    items=[lookup(country,metric,y) for y in range(start,end+1)]
    valid=[v for v in items if v.value is not None]
    pairs=[(v.year,round(v.value-u.value,4)) for u,v in zip(items,items[1:])
           if v.value is not None and u.value is not None]
    return dict(observations=len(valid),missing=[v.year for v in items if v.value is None],
                annual_changes=pairs,largest_absolute_change=max(pairs,key=lambda t:abs(t[1]),default=None),
                series=[i.evidence() for i in items])
