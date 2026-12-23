"""Usage: python -m civic 'Egypt and Kenya electricity 2020' --llm"""
import argparse
import json
from .agent import ask
from .brief import variants
from .model import DEFAULT


def main():
    parser=argparse.ArgumentParser(description='Query national indicator shares.')
    parser.add_argument('question')
    parser.add_argument('--lang',choices=['en','ar'],default='en')
    parser.add_argument('--llm',action='store_true',help='Run the local Qwen decoder')
    parser.add_argument('--model',default=DEFAULT)
    args=parser.parse_args()
    report=ask(args.question)
    if report['status']=='observed':
        if args.llm:
            from .decoder import Decoder
            report['brief']=Decoder(args.model).generate(report,args.lang)
        else:
            report['brief']=dict(mode='template',text=variants(report,args.lang)[0])
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
