"""Extract dates and country names in mention order."""
import re
from . import COUNTRIES, YEARS
from .normalize import norm

ALIASES={norm(alias):key for key,labels in COUNTRIES.items() for alias in [key,*labels]}
ALIASES.update({'uae':'ARE','الامارات العربيه المتحده':'ARE','السعوديه':'SAU'})


def entities(text):
    clean=norm(text)
    matches=[]
    for word,code in ALIASES.items():
        prefix='و?' if ord(word[0])>127 else ''
        for hit in re.finditer(r'\b'+prefix+re.escape(word)+r'\b',clean):
            matches.append((hit.start(),code))
    countries=list(dict.fromkeys(code for _,code in sorted(matches)))
    years=sorted(set(map(int,re.findall(r'\b[0-9]{4}\b',clean))))
    if not countries or len(countries)>2:
        raise ValueError('Specify one or two supported countries')
    if len(years)>2 or any(y not in YEARS for y in years):
        raise ValueError('Use dates in 2010–2024')
    if not years and not re.search(r'\b(latest|recent|احدث|اخر)\b',clean):
        raise ValueError('Specify a year or request the latest observation')
    return countries, years
