# call_gateway.py: apps talk to the gateway, never to a provider directly
from openai import OpenAI
gw = OpenAI(base_url='http://localhost:4000', api_key='sk-local-dev')
r = gw.chat.completions.create(model='smart',
        messages=[{'role': 'user', 'content': 'What is a Kubernetes readiness probe?'}])
print(r.choices[0].message.content)
