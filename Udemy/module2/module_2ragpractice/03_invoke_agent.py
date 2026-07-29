from openai import OpenAI

endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
agent_name = "RAG-HELP-DESK"
api_key = ""

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=agent_name,
    input="A customer's payment failed twice. How long until their account is suspended, and how do they update their payment method?",
)

print(f"answer: {response.output_text}")
