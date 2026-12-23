"""Only support the catalogued percentages. Reject explicit incompatible units."""
from .normalize import norm
import re

UNSUPPORTED=set(norm('''price prices bill bills costs cost tariff tariffs speed outage outages
quality contamination reliability affordability duration causes forecast forecasts predictions
why GDP salary salaries jobs unemployment population-count km mbps dollars euros
انقطاع انقطاعات قطع فواتير فاتورة اسعار سعر تكلفه تكاليف تلوث جودة سرعة اسعار ساعات
اسباب السبب لماذا ليه توقعات توقع نمو بطاله الناتج الاجور دولار جنيه'''.replace('population-count','headcount')).split())


def enforce(question,countries):
    text=norm(question)
    if any(w in UNSUPPORTED or (w.startswith('ال') and w[2:] in UNSUPPORTED) for w in text.split()):
        raise ValueError('Only population shares are covered')
    if len(countries)==1 and re.search(r'\b(and|versus|vs|with|against|بين|مقابل|مع)\s+(?![0-9])\w+',text):
        raise ValueError('Both requested countries must be supported')
    if re.search(r'\b(city|cities|province|district|rural|urban|villages|محافظه|مدينه|ريف|حضر|قري)\b',text):
        raise ValueError('Only national data is available')
