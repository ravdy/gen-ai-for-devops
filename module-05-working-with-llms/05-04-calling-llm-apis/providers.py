# providers.py: the same question to two hosted providers (optional, needs API keys in .env)
import os
from dotenv import load_dotenv
from anthropic import Anthropic
from openai import OpenAI

load_dotenv()
question = 'In two sentences, what does a Kubernetes readiness probe do?'

# Anthropic
a = Anthropic()
r1 = a.messages.create(model=os.environ['ANTHROPIC_MODEL'], max_tokens=200,
                       messages=[{'role': 'user', 'content': question}])
print('Anthropic:', ''.join(b.text for b in r1.content if b.type == 'text'))   # skip thinking blocks
print('Tokens in/out:', r1.usage.input_tokens, r1.usage.output_tokens)

# OpenAI
o = OpenAI()
r2 = o.responses.create(model=os.environ['OPENAI_MODEL'], input=question)
print('OpenAI:', r2.output_text)
print('Tokens in/out:', r2.usage.input_tokens, r2.usage.output_tokens)
