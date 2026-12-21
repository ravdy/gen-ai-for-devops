# metrics.py: Prometheus metrics for an AI service (traffic, latency, tokens, cost, tools)
from prometheus_client import Counter, Histogram, make_asgi_app, disable_created_metrics
disable_created_metrics()                     # keep /metrics short

REQUESTS = Counter('assistant_requests_total', 'Requests', ['route', 'status'])
LATENCY = Histogram('assistant_request_duration_seconds', 'Request duration',
                    buckets=(0.5, 1, 2, 5, 10, 20, 30, 60))
TOKENS = Counter('assistant_llm_tokens_total', 'LLM tokens', ['direction', 'model'])
COST = Counter('assistant_llm_cost_usd_total', 'Estimated LLM cost in USD', ['model'])
TOOL_CALLS = Counter('assistant_tool_calls_total', 'Agent tool calls', ['tool', 'status'])
NO_CONTEXT = Counter('assistant_rag_no_context_total', 'Questions the runbooks could not answer')

PRICE_PER_MTOK = {'claude-opus-5-5': (4.00, 20.00)}     # (input, output) USD; self-hosted models cost 0 here

def tokens(usage):
    model = usage['model']
    if not model:
        return
    TOKENS.labels('input', model).inc(usage['input'])
    TOKENS.labels('output', model).inc(usage['output'])
    p_in, p_out = PRICE_PER_MTOK.get(model, (0, 0))
    COST.labels(model).inc((usage['input'] * p_in + usage['output'] * p_out) / 1e6)
    usage['model'] = ''                     # count each call once

def asgi_app():
    return make_asgi_app()
