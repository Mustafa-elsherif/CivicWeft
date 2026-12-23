"""Contrast related but unsupported questions with answerable controls."""
import json
from . import ROOT
from .agent import ask


def check():
    items=json.loads((ROOT/'data/challenge.json').read_text())
    for q,expected in items:
        accepted=ask(q)['status']=='observed'
        yield dict(q=q,expected=expected,accepted=accepted)


if __name__=='__main__':
    print(json.dumps(list(check()),indent=2,ensure_ascii=False))
