from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import FunctionTool, PromptAgentDefinition
from azure.identity import DefaultAzureCredential

from helpdesk_functions import FUNCTION_SCHEMAS

PROJECT_ENDPOINT = "https://foundry-dev-east-us-bobby.services.ai.azure.com/api/projects/proj-default"
AGENT_NAME = "IT-HELP-DESK"
DEPLOYMENT_NAME = "gpt-5.4"

client = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

client.agents.create_version(
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model=DEPLOYMENT_NAME,
        instructions=(
            "You are an IT support assistant for a company. "
            "Help users with password resets, VPN issues, and software installation. "
            "Use the available tools to reset passwords, check ticket status, and open new tickets. "
            "Give clear, step-by-step answers. "
            "If the question is outside IT support topics, politely say so."
        ),
        tools=[FunctionTool(**schema) for schema in FUNCTION_SCHEMAS],
    )
)

print("AGENT CREATED")
