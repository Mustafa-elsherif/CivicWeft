"""Use the LLM for constrained wording. User text never enters the generation prompt."""
import json
from .brief import variants
from .model import verify,DEFAULT


class Decoder:
    def __init__(self,path=DEFAULT):
        from llama_cpp import Llama
        self.engine=Llama(model_path=verify(path),n_ctx=1536,n_threads=4,
                          n_threads_batch=4,seed=917,verbose=False)

    def generate(self,report,lang='en'):
        choices=variants(report,lang)
        if not choices:
            return {'mode':'no_generation','text':None}
        from llama_cpp import LlamaGrammar
        rule='root ::= '+' | '.join(json.dumps(t,ensure_ascii=False) for t in choices)
        grammar=LlamaGrammar.from_string(rule,verbose=False)
        messages=[dict(role='system',content='Write a short cited public indicator brief. Preserve source IDs.'),
                  dict(role='user',content='Choose an accurate phrasing in '+lang+' for '+choices[0])]
        output=self.engine.create_chat_completion(messages=messages,grammar=grammar,
                         max_tokens=220,temperature=0,seed=917)
        text=output['choices'][0]['message']['content']
        return {'mode':'constrained_qwen' if text in choices else 'verified_template',
                'text':text if text in choices else choices[0],
                'generated_tokens':output['usage']['completion_tokens']}
