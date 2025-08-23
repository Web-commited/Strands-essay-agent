from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent, tool
from strands_tools import calculator, current_time, python_repl
import boto3
from strands.models import BedrockModel

app= BedrockAgentCoreApp()


bedrock_model=BedrockModel(
    model_id="us.anthropic.claude-sonnet-4-20250514-v1:0",
    region="us-west-2",
    temperature=0.3,
)
@tool
def letter_counter(word: str, letter: str) -> int:
    """
    Count occurrences of a specific letter in a word.

    Args:
        word (str): The input word to search in
        letter (str): The specific letter to count

    Returns:
        int: The number of occurrences of the letter in the word
    """
    if not isinstance(word, str) or not isinstance(letter, str):
        return 0

    if len(letter) != 1:
        raise ValueError("The 'letter' parameter must be a single character")

    return word.lower().count(letter.lower())


agent = Agent(tools=[calculator, current_time, python_repl, letter_counter],
              model=bedrock_model)

message = """
I have 4 requests:

1. What is the time right now?
2. Calculate 3111696 / 74088
3. Tell me how many letter R's are in the word "strawberry" 🍓
"""


@app.entrypoint
def strands_agent_drock(payload):
    user_message=payload.get("prompt", "")
    response = agent(user_message)
    return response.message['content'][0]['text']

if __name__ == "__main__":
    app.run()