# vision.py: ask a model about a dashboard screenshot (save one as grafana.png first)
# Uses a hosted vision model (optional, paid). Local option: ollama pull llava, then see the README.
import base64, os
from dotenv import load_dotenv
from anthropic import Anthropic
load_dotenv()

img = base64.standard_b64encode(open('grafana.png', 'rb').read()).decode()
r = Anthropic().messages.create(
    model=os.environ['ANTHROPIC_MODEL'], max_tokens=500,
    messages=[{'role': 'user', 'content': [
        {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/png', 'data': img}},
        {'type': 'text', 'text': 'This is a Grafana dashboard during an incident. '
                                 'What changed, when, and what should on-call check first?'},
    ]}],
)
print(''.join(b.text for b in r.content if b.type == 'text'))   # skip thinking blocks
print('Tokens in:', r.usage.input_tokens)    # how many tokens did the image use?
