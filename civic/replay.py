"""Benchmark the CPU decoder on fixed public questions, including a missing data case."""
from time import perf_counter
import argparse
import json
from . import WEB
from .agent import ask
from .decoder import Decoder
from .model import DEFAULT,REVISION

PROMPTS=[
 ('en','Egypt internet use 2024'),('ar','استخدام الإنترنت في مصر ٢٠٢٤'),
 ('ar','الكهرباء في مصر وكينيا 2020'),('en','Jordan and Morocco sanitation coverage 2021'),
 ('ar','مياه الشرب في مصر 2010 و 2024'),('en','Internet usage in India 2012 and 2024'),
 ('en','Tunisia internet 2022'),('ar','سعر الدولار في مصر ٢٠٢٠')]


def run(path):
    decoder=Decoder(path)
    cases=[]
    for lang,q in PROMPTS:
        report=ask(q)
        started=perf_counter()
        result=decoder.generate(report,lang)
        latency=round((perf_counter()-started)*1000)
        print(q,result['mode'],latency,flush=True)
        cases.append(dict(lang=lang,question=q,report=report,result=result,ms=latency))
    return dict(model='Qwen2.5-0.5B-Instruct Q4_K_M',revision=REVISION,cpu_threads=4,cases=cases)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--model',default=DEFAULT)
    results=run(p.parse_args().model)
    (WEB/'runs.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
