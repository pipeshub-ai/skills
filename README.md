# PipesHub agent skills

Skills that teach AI agents to answer from your company's knowledge through [PipesHub](https://pipeshub.com): search, read, cite, and say plainly when nothing was found. They work with Claude (Claude Code, claude.ai, Claude Desktop, the Claude API and the Agent SDK), OpenClaw, Hermes Agent, and any agent that reads `SKILL.md` files.

| Skill | What it does |
| --- | --- |
| [`pipeshub`](skills/pipeshub/SKILL.md) | Answers questions from your company's documents, wikis, tickets and chats, with a citation for each fact, using only what the signed-in person can open. |

## Install

The skill needs the PipesHub MCP server connected to your agent: `https://app.pipeshub.com/mcp` for PipesHub Cloud, or `https://<your-host>/mcp` for a self-hosted PipesHub. Sign in with OAuth, and request only the read-only scopes listed in the skill.

No PipesHub account yet? Start a 14-day trial at [app.pipeshub.com](https://app.pipeshub.com) and connect at least one app before you connect your agent; see [Before you start](docs/claude.md#before-you-start).

**Claude Code** (plugin: PipesHub connection and skill in one step)

```text
/plugin install pipeshub --marketplace pipeshub-ai/skills
```

Then run `/mcp` and sign in. For Claude, Claude Desktop, the Claude API and the Agent SDK, see the [Claude guide](docs/claude.md).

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

**Cursor, Codex and other agents (skills.sh)**

```bash
npx skills add pipeshub-ai/skills
```

## What you can ask

See the [use-case gallery](docs/use-cases.md) for 20 examples by role: HR, IT, sales, support, engineering and more, each with a prompt you can copy.

## Does it help? We measured it

On 16 realistic company questions, Claude with PipesHub answered every one correctly and with citations, while Claude without company access answered none of the 26 runs on the 13 questions that had an answer in the documents. On 500 PDF and Word files, PipesHub cost $0.024 per question, against $0.95 for pasting every document into the prompt. Method, scripts and every run are in [benchmark/](benchmark/README.md).

## Running one agent for several people

Each person should sign in to PipesHub as themselves. On a shared agent, also keep people's conversations and notes apart, or one person's answers can reach another through the agent's own history or memory. The [setup guide](docs/openclaw-and-hermes.md) has a tested configuration for OpenClaw and Hermes Agent.

## License

MIT
