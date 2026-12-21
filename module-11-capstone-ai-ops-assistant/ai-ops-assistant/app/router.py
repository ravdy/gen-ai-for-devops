# router.py: one cheap model call decides which part of the assistant answers
from llm import chat

ROUTER = '''Classify the question. Reply with exactly one word: docs, live or both.
docs: how to do something, runbooks, procedures, past incidents. Nothing about the cluster right now.
live: the current state of pods, events or logs, and nothing about runbooks.
both: asks about the cluster right now AND what the runbook says.
Examples:
How do I rotate the TLS certificate? -> docs
What caused last month's outage? -> docs
Are the api pods restarting? -> live
The api pods are crashing, what does the runbook say? -> both'''

def route(question):
    r = chat(ROUTER, question, max_tokens=5).strip().lower().strip('.')
    return r if r in ('docs', 'live', 'both') else 'both'   # safe default
