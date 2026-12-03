# bedrock_call.py: call a model on AWS Bedrock (optional, needs AWS credentials and model access)
import os, boto3
from dotenv import load_dotenv
load_dotenv()

client = boto3.client('bedrock-runtime', region_name=os.environ['AWS_REGION'])
resp = client.converse(
    modelId=os.environ['BEDROCK_MODEL_ID'],
    system=[{'text': 'You are a concise SRE assistant.'}],
    messages=[{'role': 'user', 'content': [{'text': 'What causes ImagePullBackOff?'}]}],
    inferenceConfig={'maxTokens': 300, 'temperature': 0},
)
print(resp['output']['message']['content'][0]['text'])
print('Usage:', resp['usage'])
