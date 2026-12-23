"""Export shared policy constants and cross-runtime evaluation inputs."""
import json
from . import ROOT, WEB
from .scope import UNSUPPORTED
from .entities import ALIASES
from .route import ANCHORS, scores
from .agent import ask


def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    write(WEB/'policy.json',dict(unsupported=sorted(UNSUPPORTED),anchors=ANCHORS,aliases=ALIASES))
    probes=[]
    for name in ('probes','challenge'):
        for q,_ in json.loads((ROOT/f'data/{name}.json').read_text()):
            result=ask(q)
            probes.append(dict(q=q,score=round(max(scores(q).values()),12),status=result['status'],
                               ids=[d['id'] for d in result['evidence']]))
    write(ROOT/'tests/cases.json',probes)
