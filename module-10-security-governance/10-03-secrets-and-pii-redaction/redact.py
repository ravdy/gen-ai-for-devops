# redact.py: mask common secrets and personal data before sending text to a model.
# A starting point only: use real secret scanners and PII tools in production.
#   python redact.py              (built-in example)
#   python redact.py app.log      (redact a file)
import re, sys
PATTERNS = {
    'AWS_KEY': r'AKIA[0-9A-Z]{16}',
    'IP': r'\b\d{1,3}(\.\d{1,3}){3}\b',
    'EMAIL': r'[\w.+-]+@[\w-]+\.[\w.]+',
    'BEARER': r'(?i)bearer\s+[a-z0-9._-]+',
}

def redact(text):
    for name, pattern in PATTERNS.items():
        text = re.sub(pattern, f'[{name}]', text)
    return text

if __name__ == '__main__':
    if len(sys.argv) > 1:
        print(redact(open(sys.argv[1]).read()), end='')
    else:
        print(redact('Auth failed for ravi@example.com from 10.2.3.4 with key AKIAABCDEFGHIJKLMNOP'))
