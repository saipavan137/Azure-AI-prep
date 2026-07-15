import asyncio

from agents import Agent, Runner, function_tool


@function_tool
def get_password_reset_steps() -> str:
    """Get the steps to reset a password."""
    return """
    Steps to reset a password:
    1. Go to the password reset page
    2. Enter your email address
    3. Click the reset password button
    """


helpdesk_agent = Agent(
    name="Helpdesk Agent",
    model="gpt-5.4-mini",
    instructions=(
        "You are a helpful helpdesk agent. "
        "You are responsible for helping users reset their passwords. "
        "Use the get_password_reset_steps tool when the user asks how to reset a password."
    ),
    tools=[get_password_reset_steps],
)


async def main() -> None:
    result = await Runner.run(
        helpdesk_agent,
        "How do I reset my password?",
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
