import os
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition, CodeInterpreterTool
from dotenv import load_dotenv

load_dotenv()

# Format: "https://resource_name.ai.azure.com/api/projects/project_name"
PROJECT_ENDPOINT = os.getenv("PROJECT_ENDPOINT")
AGENT_NAME = os.getenv("AGENT_NAME")
AI_MODEL_DEPLOYMENT = os.getenv("AI_MODEL_DEPLOYMENT")

# Create clients to call Foundry API
project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()

# Create agent with code interpreter tool
agent = project.agents.create_version(
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model=AI_MODEL_DEPLOYMENT,
        instructions="You are a helpful assistant.",
        tools=[CodeInterpreterTool()],
    ),
    description="Code interpreter agent for data analysis and visualization.",
)

# Create a conversation for the agent interaction
conversation = openai.conversations.create()

# Send request to create a chart and generate a file
response = openai.responses.create(
    conversation=conversation.id,
    input="Use code to calculate what 54321 * 12345 is. Show me the code you used to calculate the answer.",
    extra_body={"agent_reference": {"name": agent.name, "type": "agent_reference"}},
)

#Response
print("Agent response:")
for message in response.output:
    if message.type == "message" and message.content:
        for content in message.content:
            if content.type == "output_text":
                print(content.text)