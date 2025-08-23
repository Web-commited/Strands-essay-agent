import asyncio
from strands import Agent
from strands_tools import calculator
import boto3
from strands.models import BedrockModel

bedrock_model=BedrockModel(
    model_id="us.anthropic.claude-sonnet-4-20250514-v1:0",
    region="us-west-2",
    temperature=0.3,
)

# Initialize our agent without a callback handler
agent = Agent(
    tools=[calculator],
    callback_handler=None,
    model=bedrock_model
)

# Async function that iterates over streamed agent events
async def process_streaming_response():
    prompt = "What is 25 * 48 and explain the calculation"

    # Get an async iterator for the agent's response stream
    agent_stream = agent.stream_async(prompt)

    # Process events as they arrive
    async for event in agent_stream:
        if "data" in event:
            # Print text chunks as they're generated
            print(event["data"], end="", flush=True)
        elif "current_tool_use" in event and event["current_tool_use"].get("name"):
            # Print tool usage information
            print(f"\n[Tool use delta for: {event['current_tool_use']['name']}]")

# Run the agent with the async event processing
asyncio.run(process_streaming_response())