from azure.ai.projects.models import AIProjectClient

PROJECT_ENDPOINT="https://foundry-dev-east-us-bobby.services.ai.azure.com/api/projects/proj-default"
AGENT_NAME="IT-HELP-DESK"
DEPLOYMENT_NAME="gpt-5.4"
AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential()
)

client. agents. create_version (
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model-DEPLOYMENT_NAME,
        instructions=(
                "You are an IT support assistant for a company."
                "Help users with password resets, VPN issues, and software installation."
                "Give clear, step-by-step answers."
                "If the question is outside IT support topics, politely say so."
            )
))

print("AGENT CREATED")
