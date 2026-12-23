"""Development set audit. The labels assess routing, not answer truth."""
import json
from collections import Counter
from . import ROOT, WEB
from .agent import ask


def evaluate():
    summary={'ar':Counter(),'en':Counter()}
    rows=[]
    for q,label in json.loads((ROOT/'data/probes.json').read_text()):
        lang='ar' if any('\u0600'<=c<='\u06ff' for c in q) else 'en'
        answer=ask(q)
        predicted=answer['evidence'][0]['metric'] if answer['evidence'] else 'other'
        counts=summary[lang]
        counts['count']+=1
        counts['correct']+=int(predicted==label)
        counts['false_accept']+=int(label=='other' and predicted!='other')
        counts['false_refusal']+=int(label!='other' and predicted=='other')
        rows.append(dict(q=q,expected=label,predicted=predicted,status=answer['status']))
    return dict(summary=summary,rows=rows)


if __name__=='__main__':
    data=evaluate()
    print(data['summary'])
    print([r['q'] for r in data['rows'] if r['expected']!=r['predicted']])
    (WEB/'evaluation.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
