# summarize.py: turn noisy error lines into a short on-call summary
#   kubectl logs deploy/checkout -n prod --since=15m | grep -i error | sort | uniq -c | sort -rn | head -50 > errors.txt
#   python summarize.py errors.txt
import sys
from llm import chat

SYSTEM = ('You help on-call engineers. From the error lines, write: '
          '1) What is happening (2 sentences) 2) Affected services '
          '3) Likely start point 4) Three first checks. Do not guess beyond the data.')
print(chat(SYSTEM, open(sys.argv[1]).read()))
