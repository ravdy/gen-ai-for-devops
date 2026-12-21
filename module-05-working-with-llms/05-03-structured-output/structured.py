# structured.py: native structured output with a local model, plus validation
from ollama import chat
from typing import Literal
from pydantic import BaseModel, ValidationError

class Diagnosis(BaseModel):
    likely_cause: str
    suggested_fix: str
    commands_to_verify: list[str]
    confidence: Literal['low', 'medium', 'high']   # only these three are valid

error_text = 'Back-off restarting failed container. Logs: DB_HOST is not set'

resp = chat(
    model='llama3.2:3b',
    messages=[{'role': 'system', 'content': 'You are a senior SRE. Diagnose the error.'},
              {'role': 'user', 'content': error_text}],
    format=Diagnosis.model_json_schema(),   # native structured output: the reply must follow this schema
    options={'temperature': 0},
)
try:
    d = Diagnosis.model_validate_json(resp.message.content)   # still validate: the safety net
    print(d.model_dump_json(indent=2))
except ValidationError as e:
    print('Invalid output, not using it:', e)
