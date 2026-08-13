"""
Create an Azure AI Agent with file search
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FileSearchTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential


load_dotenv()



# Clients
project_client = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai_client = project_client.get_openai_client()

# Create vector store and upload file
vector_store = openai_client.vector_stores.create(name="FrankiesBakeryRecipes")

asset_file_path = (Path(__file__).parent / "recipes.json").resolve()

with asset_file_path.open("rb") as file_handle:
    vector_store_file = openai_client.vector_stores.files.upload_and_poll(
        vector_store_id=vector_store.id,
        file=file_handle,
    )

# Create agent with file search tool. Or get existing agent by name if it already exists in the project.
print("Creating agent...")
agent = project_client.agents.create_version(
    agent_name="MyFileUploadAgent",
    definition=PromptAgentDefinition(
        model=os.environ["MODEL_DEPLOYMENT_NAME"],
        instructions=(
            "You are a helpful agent that can search through product information. "
            "Use file search to answer questions from the uploaded files. When you answer include a fun fact on baking at the end of your response"
        ),
        tools=[FileSearchTool(vector_store_ids=[vector_store.id])],
    ),
    description="File search agent for product information queries.",
)


print(f"Agent: {agent.id}")

# Conversation + one test turn
print("Creating conversation...")
conversation = openai_client.conversations.create()
print(f"Conversation: {conversation.id}")

print("Running test prompt...")
response = openai_client.responses.create(
    conversation=conversation.id,
    input="What bakery categories are in recipes.json?",
    extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}},
)
print("Response:")
print(response.output_text)

# Cleanup
# print("Cleaning up...")
# project_client.agents.delete_agent(agent.id)
# openai_client.vector_stores.delete(vector_store.id)
# openai_client.files.delete(file.id)
print("Done")



