# PipesHub agent skills

Skills that teach AI agents to answer from your company's knowledge through [PipesHub](https://pipeshub.com): search, read, cite, and say plainly when nothing was found. They work with any agent that reads `SKILL.md` files, including OpenClaw, Hermes Agent and Claude Code.

| Skill | What it does |
| --- | --- |
| [`pipeshub`](skills/pipeshub/SKILL.md) | Answers questions from your company's documents, wikis, tickets and chats, with a citation for each fact, using only what the signed-in person can open. |

## Install

The skill needs the PipesHub MCP server connected to your agent: `https://app.pipeshub.com/mcp` for PipesHub Cloud, or `https://<your-host>/mcp` for a self-hosted PipesHub. Sign in with OAuth, and request only the read-only scopes listed in the skill.

**OpenClaw**

```bash
mkdir -p ~/.openclaw/skills/pipeshub
curl -fsSL https://raw.githubusercontent.com/pipeshub-ai/skills/main/skills/pipeshub/SKILL.md -o ~/.openclaw/skills/pipeshub/SKILL.md
openclaw skills info pipeshub
```

**Hermes Agent**

```bash
hermes skills install pipeshub-ai/skills/skills/pipeshub
hermes chat -s pipeshub        # preload it, so the agent always follows it
```

**Claude Code, Cursor, Codex and other agents (skills.sh)**

```bash
npx skills add pipeshub-ai/skills
```

## Running one agent for several people

Each person should sign in to PipesHub as themselves. On a shared agent, also keep people's conversations and notes apart, or one person's answers can reach another through the agent's own history or memory. The [setup guide](docs/openclaw-and-hermes.md) has a tested configuration for OpenClaw and Hermes Agent.

## License

MIT
