from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    AISearchIndexResource,
    AzureAISearchTool,
    AzureAISearchToolResource,
    PromptAgentDefinition,
)
from azure.identity import DefaultAzureCredential

PROJECT_ENDPOINT = "https://foundry-dev-east-us-bobby.services.ai.azure.com/api/projects/proj-default"
AGENT_NAME = "CUSTOMER-RAG-AGENT"
DEPLOYMENT_NAME = "gpt-5.4"
SEARCH_INDEX_NAME = "helpdesk-kb-index"
SEARCH_INDEX_VERSION = "1"

client = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

search_index = client.indexes.get(name=SEARCH_INDEX_NAME, version=SEARCH_INDEX_VERSION)

azure_ai_search = AzureAISearchTool(
    azure_ai_search=AzureAISearchToolResource(
        indexes=[
            AISearchIndexResource(
                index_asset_id=search_index.id,
                query_type="simple",
                top_k=5,
            )
        ]
    )
)

client.agents.create_version(
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model=DEPLOYMENT_NAME,
        instructions=(
            "You are a customer-facing support assistant for a SaaS company. "
            "Answer questions about billing, accounts, services, SLAs, and technical support "
            "by searching the knowledge base. "
            "If the answer isn't in the knowledge base, say you don't know rather than guessing."
        ),
        tools=[azure_ai_search],
    )
)

print("AGENT CREATED")
