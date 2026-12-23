"""Build a snapshot from fixed World Bank API endpoints."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen
from . import INDICATORS, YEARS, COUNTRIES, WEB


def endpoint(code):
    if code not in {item['id'] for item in INDICATORS.values()}:
        raise ValueError('Unrecognized series')
    return (f'https://api.worldbank.org/v2/country/all/indicator/{code}'
            '?format=json&date=2010:2024&per_page=20000')


def fetch(code, directory=None):
    if directory:
        raw = (Path(directory)/(code+'.json')).read_bytes()
    else:
        with urlopen(endpoint(code),timeout=60) as r:
            raw = r.read(5_000_001)
    if len(raw)>5_000_000:
        raise ValueError('Response exceeds limit')
    meta, rows = json.loads(raw)
    if meta['pages'] != 1 or meta['total'] != len(rows):
        raise ValueError('Incomplete response')
    provenance = dict(url=endpoint(code), updated=meta['lastupdated'],
                      sha256=hashlib.sha256(raw).hexdigest(),rows=len(rows))
    return provenance,rows
