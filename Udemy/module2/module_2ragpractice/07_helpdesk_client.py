import json

from openai import OpenAI

from helpdesk_functions import FUNCTIONS

endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
agent_name = "IT-HELP-DESK"
api_key = ""

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=agent_name,
    input="I'm locked out of my account, my username is jdoe. Can you reset my password and open a ticket to track it?",
)

while any(item.type == "function_call" for item in response.output):
    tool_outputs = []
    for item in response.output:
        if item.type != "function_call":
            continue
        arguments = json.loads(item.arguments)
        result = FUNCTIONS[item.name](**arguments)
        tool_outputs.append({
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": json.dumps(result),
        })

    response = client.responses.create(
        model=agent_name,
        previous_response_id=response.id,
        input=tool_outputs,
    )

print(f"answer: {response.output_text}")
