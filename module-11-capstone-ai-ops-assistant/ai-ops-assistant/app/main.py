# main.py: the AI Ops Assistant API: /ask, /healthz, /readyz, /metrics
import json, time
from fastapi import FastAPI, Response
from pydantic import BaseModel
from ask import answer, retrieve, collection, NOT_FOUND
from router import route
from redact import redact
import agent, llm, metrics

app = FastAPI(title='AI Ops Assistant')
app.mount('/metrics', metrics.asgi_app())

class Question(BaseModel):
    question: str
    user: str = 'anonymous'

def audit(**fields):                      # one JSON line per event, for the SIEM
    print(json.dumps({'time': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), **fields}), flush=True)

@app.post('/ask')
def ask(q: Question):
    question, start = redact(q.question), time.time()
    which = route(question)
    metrics.tokens(llm.USAGE)
    try:
        if which == 'docs':
            text = answer(question)
            metrics.tokens(llm.USAGE)
            if NOT_FOUND in text:
                metrics.NO_CONTEXT.inc()
        else:
            context = retrieve(question) if which == 'both' else ''
            text = agent.investigate(question, context,
                on_tool=lambda name, args, status: (metrics.TOOL_CALLS.labels(name, status).inc(),
                                                    audit(user=q.user, tool=name, args=args, status=status)),
                on_usage=lambda model, i, o: metrics.tokens({'model': model, 'input': i, 'output': o}))
        status = 'ok'
    except Exception as e:
        text, status = f'error: {type(e).__name__}', 'error'
    metrics.REQUESTS.labels(which, status).inc()
    metrics.LATENCY.observe(time.time() - start)
    audit(user=q.user, route=which, status=status, question=question)
    return {'route': which, 'answer': text}

@app.get('/healthz')
def healthz():                            # liveness: is the process alive?
    return {'ok': True}

@app.get('/readyz')
def readyz(response: Response):           # readiness: is the index loaded?
    try:
        chunks = collection().count()
    except Exception:
        chunks = 0
    if chunks == 0:
        response.status_code = 503        # no traffic until ingestion has run
    return {'ready': chunks > 0, 'chunks': chunks}
