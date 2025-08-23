import boto3
import json

client = boto3.client('bedrock-agentcore', region_name='us-west-2')
payload = json.dumps({
    "input": {"prompt": "Explain machine learning in simple terms"}
})

response = client.invoke_agent_runtime(
    runtimeSessionId='<session-id, at least 33 characters>',
    agentRuntimeArn='<Your Agent ARN Here>',
    qualifier='DEFAULT',
    payload=payload,
)

response_body = response['response'].read()
response_data = json.loads(response_body)
print("Agent Response:", response_data)