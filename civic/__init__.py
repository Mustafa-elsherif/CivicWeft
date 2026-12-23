"""CivicWeft public indicator catalog."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / 'web'
CAT = json.loads((WEB/'catalog.json').read_text(encoding='utf8'))
COUNTRIES, INDICATORS = CAT['countries'], CAT['indicators']
YEARS = range(CAT['years'][0],CAT['years'][1]+1)


def source(metric, country):
    if country not in COUNTRIES:
        raise ValueError('Unknown country')
    return 'https://data.worldbank.org/indicator/'+INDICATORS[metric]['id']+'?locations='+CAT['iso2'][country]
