"""Shared lightweight Arabic and English normalization."""
import re
import unicodedata

TABLE=str.maketrans('إأآٱىة٠١٢٣٤٥٦٧٨٩','اااايه0123456789')


def norm(value):
    text=unicodedata.normalize('NFKC',value).lower().translate(TABLE)
    text=re.sub('[\u064b-\u065f\u0670ـ]','',text)
    return ' '.join(re.findall(r'[a-z0-9\u0621-\u064a]+',text))


def grams(text):
    return [w[i:i+n] for w in norm(text).split() for n in [3,4,5]
            for i in range(len(w)-n+1)]
