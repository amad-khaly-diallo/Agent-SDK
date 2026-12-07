import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, ResultMessage

async def main():
    
    options = ClaudeAgentOptions(
        model="claude-sonnet-5",
        allowed_tools=["Read", "Glob", "Grep"],
        max_turns=8,
        cwd="../../",
    )
    
    async for message in query(
        prompt="what's the project working directory",
        options = options
    ):
        if isinstance(message, ResultMessage) and not message.is_error:
            print(message.result)


asyncio.run(main())