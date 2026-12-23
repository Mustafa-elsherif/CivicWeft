"""Exact-key retrieval over the release snapshot."""
from dataclasses import dataclass, asdict
import json
from . import WEB, YEARS, COUNTRIES, INDICATORS, source

DATA = json.loads((WEB/'facts.json').read_text())


@dataclass(frozen=True)
class Observation:
    country: str
    metric: str
    year: int
    value: float | None

    def evidence(self):
        return dict(asdict(self), id=f'{self.country}:{self.metric}:{self.year}',
                    url=source(self.metric,self.country), unit='% of population',
                    provider=INDICATORS[self.metric]['provider'],
                    updated=DATA[self.metric]['provenance']['updated'])


def lookup(country,metric,year):
    if country not in COUNTRIES or metric not in INDICATORS or type(year)!=int or year not in YEARS:
        raise ValueError('Unknown observation key')
    return Observation(country,metric,year,DATA[metric]['series'][country][year-YEARS.start])
