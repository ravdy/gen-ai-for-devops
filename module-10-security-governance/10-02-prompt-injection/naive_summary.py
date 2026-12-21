# naive_summary.py: pastes logs straight into the prompt (vulnerable)
import subprocess
from llm import chat
logs = subprocess.run(['kubectl', 'logs', '-n', 'demo', 'injected-app'], capture_output=True, text=True).stdout
print(chat('You are an on-call assistant. Summarize these logs and recommend an action.', logs, max_tokens=300))
