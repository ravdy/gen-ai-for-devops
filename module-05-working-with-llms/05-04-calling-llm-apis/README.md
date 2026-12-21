# Lecture 5.4: Calling LLM APIs, AWS Bedrock and local models

Part of [Module 05](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 5.4:** Calling LLM APIs, AWS Bedrock and local models

## Files

| File | What it is |
|------|------------|
| `providers.py` | The same question to Anthropic and OpenAI (optional, paid) |
| `bedrock_call.py` | Calls a model on AWS Bedrock (optional, paid) |
| `bedrock-policy.json` | Minimum IAM policy for Bedrock |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-05-working-with-llms/05-04-calling-llm-apis
ollama run llama3.2:3b "Explain a Kubernetes liveness probe in two sentences."
curl -s localhost:11434/v1/chat/completions -d '{"model":"llama3.2:3b","messages":[{"role":"user","content":"What causes ImagePullBackOff? One sentence."}]}' | jq -r '.choices[0].message.content'
python providers.py      # optional: needs your own API keys in .env
python bedrock_call.py   # optional: needs AWS credentials
```

The paid steps are optional. Every later lab works on the free Ollama track.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
