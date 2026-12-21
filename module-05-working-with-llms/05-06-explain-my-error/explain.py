#!/usr/bin/env python3
# explain.py: pipe a failing command into this script to get a structured explanation
#   kubectl apply -f broken.yaml 2>&1 | python explain.py
#   kubectl describe pod <name> 2>&1 | python explain.py --provider anthropic
import os, sys, json, argparse
from dotenv import load_dotenv
from typing import Literal
from pydantic import BaseModel, ValidationError

load_dotenv()

class Diagnosis(BaseModel):
    likely_cause: str
    suggested_fix: str
    commands_to_verify: list[str]
    confidence: Literal['low', 'medium', 'high']

SYSTEM = ('You are a senior SRE. Explain the error. Only suggest read-only commands. '
          'If unsure, set confidence to low. Reply ONLY with JSON keys: '
          'likely_cause, suggested_fix, commands_to_verify, confidence.')

def ask_anthropic(text):
    from anthropic import Anthropic
    r = Anthropic().messages.create(model=os.environ['ANTHROPIC_MODEL'], max_tokens=600,
        temperature=0, system=SYSTEM, messages=[{'role': 'user', 'content': text}])
    return ''.join(b.text for b in r.content if b.type == 'text')   # skip thinking blocks

def ask_ollama(text):
    from openai import OpenAI
    c = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')
    r = c.chat.completions.create(model='llama3.2:3b', temperature=0,
        messages=[{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': text}],
        response_format={'type': 'json_schema',   # native structured output: the reply must follow the schema
                         'json_schema': {'name': 'diagnosis', 'schema': Diagnosis.model_json_schema()}})
    return r.choices[0].message.content

PROVIDERS = {'anthropic': ask_anthropic, 'ollama': ask_ollama}

parser = argparse.ArgumentParser()
parser.add_argument('--provider', default='ollama', choices=PROVIDERS)
args = parser.parse_args()

error_text = sys.stdin.read()[-8000:]   # keep only the last 8000 characters
raw = PROVIDERS[args.provider](error_text)
try:
    d = Diagnosis(**json.loads(raw))
except (json.JSONDecodeError, ValidationError):
    sys.exit('Could not parse model output. Raw output:\n' + raw)

print(f'Cause:      {d.likely_cause}')
print(f'Fix:        {d.suggested_fix}')
print(f'Confidence: {d.confidence}')
print('Verify with:')
for c in d.commands_to_verify:
    print(f'  $ {c}')
