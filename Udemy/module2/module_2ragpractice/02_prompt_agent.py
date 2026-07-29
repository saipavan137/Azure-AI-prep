from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FileSearchTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential

PROJECT_ENDPOINT = "https://foundry-dev-east-us-bobby.services.ai.azure.com/api/projects/proj-default"
AGENT_NAME = "RAG-HELP-DESK"
DEPLOYMENT_NAME = "gpt-5.4"
DOCS_DIR = Path(__file__).parent / "06_RAG"

client = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)
openai_client = client.get_openai_client()

files = [
    openai_client.files.create(file=doc.open("rb"), purpose="assistants")
    for doc in DOCS_DIR.glob("*.md")
]

vector_store = openai_client.vector_stores.create(
    name="helpdesk-knowledge-base",
    file_ids=[file.id for file in files],
)

file_search = FileSearchTool(vector_store_ids=[vector_store.id])

client.agents.create_version(
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model=DEPLOYMENT_NAME,
        instructions=(
            "You are a customer support assistant for a SaaS company. "
            "Answer questions about billing, accounts, services, SLAs, and technical support "
            "using the knowledge base provided to you. "
            "If the answer isn't in the knowledge base, say you don't know rather than guessing."
        ),
        tools=[file_search],
    )
)

print("AGENT CREATED")
