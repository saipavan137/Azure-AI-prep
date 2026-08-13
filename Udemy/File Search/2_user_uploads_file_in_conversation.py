"""
Get existing agent and have user upload a file in conversation.
Simulates a user attaching faq.json and asking questions about it.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential


load_dotenv()



# Clients
project_client = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai_client = project_client.get_openai_client()

# Get existing agent
print("Getting agent...")
agent_details = project_client.agents.get(agent_name="MyFileUploadAgent")
latest_version = agent_details.versions.latest.version
agent = project_client.agents.get_version(
    agent_name="MyFileUploadAgent",
    agent_version=latest_version,
)
print(f"Agent: {agent.name} (v{agent.version})")


# Create conversation
print("Creating conversation...")
conversation = openai_client.conversations.create()
print(f"Conversation: {conversation.id}")

# First turn without uploaded file
print("Question 1...")
response = openai_client.responses.create(
    conversation=conversation.id,
    input="What kind of agent are you?",
    extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}},
)
print("Response 1:")
print(response.output_text)

# Upload a file during the same conversation
print("Creating vector store...")
vector_store = openai_client.vector_stores.create(name="FrankiesBakeryFAQ")
print(f"Vector store: {vector_store.id}")

faq_path = (Path(__file__).parent / "faq.json").resolve()
print("Uploading faq.json...")
with faq_path.open("rb") as file_handle:
    openai_client.vector_stores.files.upload_and_poll(
        vector_store_id=vector_store.id,
        file=file_handle,
    )
print("File uploaded")

# Follow-up turn with uploaded file
print("Question 2...")
response = openai_client.responses.create(
    conversation=conversation.id,
    input="I just uploaded faq.json. What does it say about Frankie's Bakery?",
    tools=[
        {
            "type": "file_search",
            "vector_store_ids": [vector_store.id],
            "max_num_results": 5,
        }
    ],
    tool_choice="required",
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
)
print("Response 2:")
print(response.output_text)

# Cleanup
# print("Cleaning up by removing vector store...")
# openai_client.vector_stores.delete(vector_store.id)
print("Done")



