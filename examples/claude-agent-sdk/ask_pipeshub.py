"""Ask a question about your company's documents with the Claude Agent SDK and PipesHub.

    pip install claude-agent-sdk
    export PIPESHUB_TOKEN=...            # a PipesHub personal access token (read-only by default)
    export PIPESHUB_URL=https://app.pipeshub.com   # or your self-hosted address
    python ask_pipeshub.py "What is our travel meal allowance?"
"""
import asyncio, os, sys

from claude_agent_sdk import AssistantMessage, ClaudeAgentOptions, ResultMessage, TextBlock, query

PIPESHUB_URL = os.environ.get("PIPESHUB_URL", "https://app.pipeshub.com").rstrip("/")

options = ClaudeAgentOptions(
    system_prompt=(
        "Answer from the company's documents using the pipeshub tools. Search first, read the best "
        "results, and cite each fact. If PipesHub finds nothing, say so plainly instead of guessing."
    ),
    mcp_servers={
        "pipeshub": {
            "type": "http",
            "url": f"{PIPESHUB_URL}/mcp",
            "headers": {"Authorization": f"Bearer {os.environ['PIPESHUB_TOKEN']}"},
        }
    },
    allowed_tools=["mcp__pipeshub__*"],  # PipesHub tools only: no shell, no file access
    tools=[],                            # no built-in Claude Code tools
    setting_sources=[],                  # ignore local Claude Code settings
)


async def main(question: str) -> None:
    async for message in query(prompt=question, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)
        elif isinstance(message, ResultMessage):
            print(f"\n[{message.num_turns} turns, {message.duration_ms / 1000:.1f}s]", file=sys.stderr)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What can you find in PipesHub about our travel policy?"))
