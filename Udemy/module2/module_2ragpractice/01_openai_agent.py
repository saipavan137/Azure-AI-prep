from openai import OpenAI

endpoint = "https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
deployment_name = "gpt-5.4"
api_key = ""

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    instructions="You are a customer support assistant for a SaaS company.",
    input="What's the difference between the Starter and Growth plans?",
)

print(f"answer: {response.output_text}")
