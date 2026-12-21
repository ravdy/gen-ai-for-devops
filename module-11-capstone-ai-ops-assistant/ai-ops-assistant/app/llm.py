# llm.py: one function for every lab. Set LLM_PROVIDER: ollama (free), anthropic, openai or bedrock.
# USAGE holds the token counts of the last call, for the metrics.
import os
from dotenv import load_dotenv
load_dotenv()
PROVIDER = os.getenv('LLM_PROVIDER', 'ollama')
USAGE = {'model': '', 'input': 0, 'output': 0}

def chat(system, user, max_tokens=800):
    if PROVIDER == 'ollama':
        from ollama import Client
        model = os.getenv('OLLAMA_MODEL', 'llama3.2:3b')
        r = Client(host=os.getenv('OLLAMA_HOST', 'http://localhost:11434')).chat(
            model=model, messages=[{'role': 'system', 'content': system}, {'role': 'user', 'content': user}],
            options={'temperature': 0, 'num_predict': max_tokens})
        USAGE.update(model=model, input=r.prompt_eval_count or 0, output=r.eval_count or 0)
        return r.message.content
    if PROVIDER == 'anthropic':
        from anthropic import Anthropic
        model = os.environ['ANTHROPIC_MODEL']
        r = Anthropic().messages.create(model=model, max_tokens=max_tokens,
                                        system=system, messages=[{'role': 'user', 'content': user}])
        USAGE.update(model=model, input=r.usage.input_tokens, output=r.usage.output_tokens)
        return ''.join(b.text for b in r.content if b.type == 'text')   # skip thinking blocks
    raise ValueError(f'Unknown LLM_PROVIDER: {PROVIDER}')
