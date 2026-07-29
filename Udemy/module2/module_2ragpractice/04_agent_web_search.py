from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition, WebSearchTool
from azure.identity import DefaultAzureCredential
from openai import OpenAI

PROJECT_ENDPOINT = "https://foundry-dev-east-us-bobby.services.ai.azure.com/api/projects/proj-default"
OPENAI_ENDPOINT = "https://foundry-dev-eus-01.services.ai.azure.com/openai/v1"
AGENT_NAME = "RAG-HELP-DESK-WEB"
DEPLOYMENT_NAME = "gpt-5.4"
api_key = ""

project_client = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

project_client.agents.create_version(
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model=DEPLOYMENT_NAME,
        instructions=(
            "You are a customer support assistant for a SaaS company. "
            "Use the knowledge base for questions about billing, accounts, services, SLAs, "
            "and technical support. For anything outside the knowledge base, such as current "
            "events or third-party product news, use web search and cite your sources."
        ),
        tools=[WebSearchTool()],
    )
)

print("AGENT CREATED")

client = OpenAI(
    base_url=OPENAI_ENDPOINT,
    api_key=api_key
)

response = client.responses.create(
    model=AGENT_NAME,
    input="Are there any recent outages reported for Microsoft Azure that could be affecting our VPN service today?",
)

print(f"answer: {response.output_text}")
