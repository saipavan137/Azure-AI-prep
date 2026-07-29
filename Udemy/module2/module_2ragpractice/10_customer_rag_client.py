from openai import OpenAI

endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
agent_name = "CUSTOMER-RAG-AGENT"
api_key = ""

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=agent_name,
    input="What's the response time for a critical severity issue if I'm on the Priority support tier?",
)

print(f"answer: {response.output_text}")
