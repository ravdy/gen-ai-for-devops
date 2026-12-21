# Copy to .github/scripts/review.py in your own repo.
import os, sys
from anthropic import Anthropic
diff = open(sys.argv[1]).read() or 'No infra changes.'
SYSTEM = ('Review this infra diff. Check security, cost, reliability, best practices. '
          'List at most 5 findings as bullets with file and reason. If fine, say so. Be brief.')
r = Anthropic().messages.create(model=os.environ['ANTHROPIC_MODEL'], max_tokens=2000,
        system=SYSTEM, messages=[{'role': 'user', 'content': diff}])
text = ''.join(b.text for b in r.content if b.type == 'text')   # skip thinking blocks
print('### AI review (advisory)\n\n' + text)
