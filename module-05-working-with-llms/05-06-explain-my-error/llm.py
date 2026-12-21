# llm.py: one function for every lab. Set LLM_PROVIDER in .env: ollama (free), anthropic, openai or bedrock.
import os
from dotenv import load_dotenv
load_dotenv()
PROVIDER = os.getenv('LLM_PROVIDER', 'ollama')

def chat(system, user, max_tokens=800):
    if PROVIDER == 'ollama':
        from ollama import chat as ollama_chat
        r = ollama_chat(model=os.getenv('OLLAMA_MODEL', 'llama3.2:3b'),
                        messages=[{'role': 'system', 'content': system},
                                  {'role': 'user', 'content': user}],
                        options={'temperature': 0})
        return r.message.content
    if PROVIDER == 'anthropic':
        from anthropic import Anthropic
        r = Anthropic().messages.create(model=os.environ['ANTHROPIC_MODEL'], max_tokens=max_tokens,
                                        system=system, messages=[{'role': 'user', 'content': user}])
        return ''.join(b.text for b in r.content if b.type == 'text')   # skip thinking blocks
    if PROVIDER == 'openai':
        from openai import OpenAI
        r = OpenAI().responses.create(model=os.environ['OPENAI_MODEL'], instructions=system, input=user)
        return r.output_text
    if PROVIDER == 'bedrock':
        import boto3
        r = boto3.client('bedrock-runtime', region_name=os.environ['AWS_REGION']).converse(
            modelId=os.environ['BEDROCK_MODEL_ID'], system=[{'text': system}],
            messages=[{'role': 'user', 'content': [{'text': user}]}],
            inferenceConfig={'maxTokens': max_tokens})
        return r['output']['message']['content'][0]['text']
    raise ValueError(f'Unknown LLM_PROVIDER: {PROVIDER}')

if __name__ == '__main__':
    print(f'Provider: {PROVIDER}')
    print(chat('You are a helpful SRE.', 'In one sentence, what is a Kubernetes pod?'))
