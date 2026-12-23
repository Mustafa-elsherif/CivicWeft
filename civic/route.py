from collections import Counter
import json
import math
from . import WEB
from .normalize import grams, norm

MODEL=json.loads((WEB/'router.json').read_text())
ANCHORS={'internet':['internet','online','الانترنت','النت'],
         'water':['water','المياه','مياه','ميه'],
         'electricity':['electricity','electric','electrification','كهرباء','كهربا','الكهرباء'],
         'sanitation':['sanitation','toilet','الصرف','صرف']}


def scores(text):
    features=MODEL['features']
    weighted=[((1+math.log(n))*features[g][0],features[g][1:])
              for g,n in Counter(grams(text)).items() if g in features]
    length=math.sqrt(sum(x*x for x,_ in weighted)) or 1
    logits=[b+sum(x*w[i]/length for x,w in weighted) for i,b in enumerate(MODEL['bias'])]
    exps=[math.exp(v-max(logits)) for v in logits]
    return {k:v/sum(exps) for k,v in zip(MODEL['classes'],exps)}


def route(text):
    words=set(norm(text).split())
    anchors=[key for key,variants in ANCHORS.items() if any(
        v in words or ('و'+v) in words for v in variants)]
    if len(anchors)>1:
        raise ValueError('Ask about one indicator at a time')
    probs=scores(text)
    best=max(probs,key=probs.get)
    if best=='other' or probs[best]<.47 or (anchors and best not in anchors):
        raise ValueError('Not enough evidence to select an indicator')
    return best,round(probs[best],5)
