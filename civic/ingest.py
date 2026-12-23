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


def validate(code, rows):
    cells = {}
    for row in rows:
        if row['indicator']['id'] != code:
            raise ValueError('Unexpected series')
        country, year, value = row['countryiso3code'], int(row['date']), row['value']
        if country not in COUNTRIES:
            continue
        if year not in YEARS or (country,year) in cells:
            raise ValueError('Unexpected or duplicate observation')
        if value is not None and (type(value) not in (int,float) or not 0 <= value <= 100):
            raise ValueError('Not a population percentage')
        cells[country,year] = value
    if len(cells)!=len(YEARS)*len(COUNTRIES):
        raise ValueError('Missing row, expected an explicit null for absent values')
    return {c:[cells[c,y] for y in YEARS] for c in COUNTRIES}


def snapshot(directory=None):
    result = {}
    for key,item in INDICATORS.items():
        meta, rows = fetch(item['id'],directory)
        result[key] = dict(provenance=meta, series=validate(item['id'],rows))
    return result


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--directory')
    data = snapshot(parser.parse_args().directory)
    (WEB/'facts.json').write_text(json.dumps(data,indent=1,allow_nan=False)+'\n')
