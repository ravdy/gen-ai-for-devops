# agent.py: a read-only Kubernetes troubleshooting agent (uses a hosted model for reliable tool use)
import os, json
from dotenv import load_dotenv
from anthropic import Anthropic
from kubernetes import client, config
load_dotenv(); config.load_kube_config()
v1 = client.CoreV1Api()

def get_pods(namespace):
    return '\n'.join(f'{p.metadata.name} phase={p.status.phase}' for p in v1.list_namespaced_pod(namespace).items)
def describe_pod(namespace, name):
    p = v1.read_namespaced_pod(name, namespace)
    return json.dumps([cs.to_dict() for cs in (p.status.container_statuses or [])], default=str)[:3000]
def get_pod_logs(namespace, name, tail=50):
    try: return v1.read_namespaced_pod_log(name, namespace, tail_lines=tail)
    except Exception as e: return f'error: {e}'
def get_events(namespace):
    return '\n'.join(f'{e.involved_object.name}: {e.reason} {e.message}' for e in v1.list_namespaced_event(namespace).items[-30:])

TOOLS_IMPL = {'get_pods': get_pods, 'describe_pod': describe_pod,
              'get_pod_logs': get_pod_logs, 'get_events': get_events}
ns = {'namespace': {'type': 'string'}}
TOOLS = [
  {'name': 'get_pods', 'description': 'List pods and status. Read-only.',
   'input_schema': {'type': 'object', 'properties': ns, 'required': ['namespace']}},
  {'name': 'describe_pod', 'description': 'Container statuses for a pod. Read-only.',
   'input_schema': {'type': 'object', 'properties': {**ns, 'name': {'type': 'string'}}, 'required': ['namespace', 'name']}},
  {'name': 'get_pod_logs', 'description': 'Last log lines of a pod. Read-only.',
   'input_schema': {'type': 'object', 'properties': {**ns, 'name': {'type': 'string'}, 'tail': {'type': 'integer'}}, 'required': ['namespace', 'name']}},
  {'name': 'get_events', 'description': 'Recent events in a namespace. Read-only.',
   'input_schema': {'type': 'object', 'properties': ns, 'required': ['namespace']}},
]

ai = Anthropic()
messages = [{'role': 'user', 'content': 'Why are pods failing in the demo namespace? Give cause and fix for each.'}]
for step in range(10):                      # step limit = circuit breaker
    resp = ai.messages.create(model=os.environ['ANTHROPIC_MODEL'], max_tokens=1500,
        system='You are a careful SRE. Use tools to investigate. Never guess.', tools=TOOLS, messages=messages)
    messages.append({'role': 'assistant', 'content': resp.content})
    if resp.stop_reason != 'tool_use':
        print(''.join(b.text for b in resp.content if b.type == 'text')); break
    results = []
    for b in resp.content:
        if b.type == 'tool_use':
            print(f'[step {step}] tool={b.name} input={b.input}')     # audit log
            out = TOOLS_IMPL[b.name](**b.input) if b.name in TOOLS_IMPL else 'tool not allowed'
            results.append({'type': 'tool_result', 'tool_use_id': b.id, 'content': str(out)[:4000]})
    messages.append({'role': 'user', 'content': results})
else:
    print('Stopped: step limit reached')
