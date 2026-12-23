"""Construct citation-preserving answer variants from verified numeric cells."""
from . import COUNTRIES,INDICATORS
from .store import lookup


def variants(report,lang='en'):
    if report['status']!='observed':
        return []
    evidence=report['evidence']
    if lang not in ('en','ar') or len(evidence) not in (1,2):
        raise ValueError('Invalid brief request')
    ar=lang=='ar'
    lines=[]
    for i,d in enumerate(evidence,1):
        if lookup(d['country'],d['metric'],d['year']).evidence()!=d:
            raise ValueError('Evidence differs from source')
        name=COUNTRIES[d['country']][int(ar)]
        label=INDICATORS[d['metric']][lang]
        year=d['year']
        value=f"{d['value']:.2f}%"
        if ar:
            lines.append([f'{label} في {name} عام {year}: {value} [{i}].',
                          f'{name}، {year} — {label}: {value} [{i}].'])
        else:
            lines.append([f'{label} in {name} ({year}): {value} [{i}].',
                          f'{name}, {year} — {label.lower()}: {value} [{i}].'])
    if len(lines)==1:
        return lines[0]
    a,b=evidence
    delta=round(b['value']-a['value'],2)
    if delta!=report['delta_pp'] or a['metric']!=b['metric']:
        raise ValueError('Unsupported difference')
    diff=(f'الفرق بين القيمة الثانية والأولى: {delta:+.2f} نقطة مئوية [1][2].' if ar
          else f'Second minus first: {delta:+.2f} percentage points [1][2].')
    return [' '.join([x,y,diff]) for x in lines[0] for y in lines[1]]
