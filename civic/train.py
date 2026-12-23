"""Export a sparse TF-IDF logistic router as portable data, never executable pickle."""
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from .normalize import grams
from . import WEB,ROOT


def train():
    labels=json.loads((ROOT/'data/phrases.json').read_text())
    pairs=[(phrase,label) for label,examples in labels.items() for phrase in examples]
    if len(set(p[0] for p in pairs))!=len(pairs):
        raise ValueError('Duplicate training phrases')
    phrases,y=zip(*pairs)
    vec=TfidfVectorizer(analyzer=grams,sublinear_tf=True)
    x=vec.fit_transform(phrases)
    model=LogisticRegression(C=18,class_weight='balanced',max_iter=600,random_state=42).fit(x,y)
    data=dict(samples=len(y),classes=model.classes_.tolist(),bias=model.intercept_.tolist(),
              features={key:[float(vec.idf_[i]),*model.coef_[:,i].round(8).tolist()]
                        for i,key in enumerate(vec.get_feature_names_out())})
    return data


if __name__=='__main__':
    (WEB/'router.json').write_text(json.dumps(train(),ensure_ascii=False,separators=(',',':'))+'\n')
