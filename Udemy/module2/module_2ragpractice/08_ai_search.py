from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import AzureAISearchIndex
from azure.core.credentials import AzureKeyCredential
from azure.identity import DefaultAzureCredential
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchableField, SearchFieldDataType, SearchIndex, SimpleField

SEARCH_ENDPOINT = "https://foundry-dev-eus-search.search.windows.net"
SEARCH_API_KEY = ""
SEARCH_INDEX_NAME = "helpdesk-kb-index"
PROJECT_ENDPOINT = "https://foundry-dev-east-us-bobby.services.ai.azure.com/api/projects/proj-default"
PROJECT_CONNECTION_NAME = "helpdesk-ai-search"
DOCS_DIR = Path(__file__).parent / "06_RAG"

search_credential = AzureKeyCredential(SEARCH_API_KEY)

index_client = SearchIndexClient(endpoint=SEARCH_ENDPOINT, credential=search_credential)
index_client.create_or_update_index(
    SearchIndex(
        name=SEARCH_INDEX_NAME,
        fields=[
            SimpleField(name="id", type=SearchFieldDataType.STRING, key=True),
            SearchableField(name="title", filterable=True),
            SearchableField(name="content"),
        ],
    )
)

search_client = SearchClient(endpoint=SEARCH_ENDPOINT, index_name=SEARCH_INDEX_NAME, credential=search_credential)
documents = [
    {
        "id": doc.stem,
        "title": doc.stem.replace("-", " ").title(),
        "content": doc.read_text(encoding="utf-8"),
    }
    for doc in DOCS_DIR.glob("*.md")
]
search_client.upload_documents(documents)

print(f"UPLOADED {len(documents)} DOCUMENTS TO '{SEARCH_INDEX_NAME}'")

project_client = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

index = project_client.indexes.create_or_update(
    name=SEARCH_INDEX_NAME,
    version="1",
    index=AzureAISearchIndex(
        connection_name=PROJECT_CONNECTION_NAME,
        index_name=SEARCH_INDEX_NAME,
    ),
)

print(f"INDEX REGISTERED: {index.name} v{index.version} (asset id: {index.id})")
