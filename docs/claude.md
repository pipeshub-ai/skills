# PipesHub with Claude

PipesHub gives Claude your company's knowledge: documents, wikis, tickets and chats from 50+ apps. Every answer is cited, and Claude sees only what the signed-in person is allowed to see. Pick the Claude product you use:

| You use | Setup | Time |
| --- | --- | --- |
| **Claude Code** | Install the plugin with one command, then sign in once | 1 minute |
| **Claude (claude.ai) or Claude Desktop** | Add PipesHub as a custom connector | 2 minutes |
| **Claude API** (your own app) | Pass PipesHub as an MCP server in the request | A few lines of code |
| **Claude Agent SDK** | Add PipesHub to `mcp_servers` | A few lines of code |

## Before you start

You need a PipesHub account with at least one app connected, because Claude can only find what PipesHub has indexed.

1. **No account yet?** Start a 14-day trial at [app.pipeshub.com](https://app.pipeshub.com), signing up with your work email, Google or Microsoft.
2. **Connect one app** where your answers live, such as Google Drive, Confluence or Slack. Each connector has a setup guide in [the PipesHub docs](https://docs.pipeshub.com).
3. **Wait for indexing to finish**, then follow the steps for your Claude product below.

If you create your PipesHub account during Claude's sign-in, PipesHub doesn't take you back to Claude afterwards, so the first connection doesn't finish. Start the sign-in again (in Claude Code, run `/mcp` again; in claude.ai, click **Connect** again) and click **Allow**.

Self-hosting PipesHub? Replace `https://app.pipeshub.com` with your own address everywhere below.

## Claude Code

```text
/plugin install pipeshub --marketplace pipeshub-ai/skills
```

Using a Claude Code version older than 2.1.275? Run `/plugin marketplace add pipeshub-ai/skills` first, then `/plugin install pipeshub@pipeshub`.

Then run `/mcp`, choose **pipeshub**, and sign in to PipesHub in your browser. That's it. Ask something like *"What does our travel policy say about hotel limits in London?"*

The plugin does two things:

- It **connects PipesHub's MCP server** with read-only permissions: search, read and cite. It can't change or delete company documents. The one thing it can write is a PipesHub chat conversation, and only when you ask it to use PipesHub's own assistant.
- It **adds the PipesHub skill**, which tells Claude how to answer from company knowledge: search first, read the best sources, cite every fact, and say plainly when nothing was found.

The plugin connects to PipesHub Cloud by default. For a self-hosted PipesHub, run `/plugin configure pipeshub@pipeshub` and set the address. In a script or CI job, where no one can sign in through a browser, use a personal access token instead:

```bash
claude mcp add --transport http pipeshub https://app.pipeshub.com/mcp \
  --header 'Authorization: Bearer ${PIPESHUB_TOKEN}'
```

The single quotes matter: Claude Code saves `${PIPESHUB_TOKEN}` and reads the variable each time it starts, so the token itself never lands in its config file.

## Claude and Claude Desktop

1. Open **Customize → Connectors** ([claude.ai/customize/connectors](https://claude.ai/customize/connectors)), click **+**, then **Add custom connector**.
2. Name it *PipesHub*, enter `https://app.pipeshub.com/mcp`, and click **Continue**. Leave the advanced settings empty; Claude registers itself with PipesHub automatically.
3. Click **Connect** and sign in to PipesHub. On the PipesHub consent page, you can untick any permission you don't want Claude to have. For read-only use, untick the write permissions under *Knowledge Base* and *Connectors*.
4. In a chat, make sure the PipesHub connector is turned on in the chat's connector menu.

On Team and Enterprise plans, an owner first adds the connector under **Organization settings → Connectors**. Members then connect it under **Customize → Connectors**, and each person signs in to PipesHub as themselves. Claude connects from Anthropic's servers, so a self-hosted PipesHub must be reachable over public HTTPS for claude.ai, Claude Desktop and the Claude API. Claude Desktop uses the same connectors as claude.ai, so there's nothing else to install.

To make Claude follow PipesHub's answering rules (cite every fact; say when nothing was found), you can also add the [skill](../skills/pipeshub/SKILL.md) to Claude where your plan supports custom skills (**Settings → Capabilities**).

## Claude API

Use the [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector). Pass a PipesHub personal access token. Personal access tokens are read-only unless you add more permissions when you create one.

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "anthropic-beta: mcp-client-2025-11-20" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1500,
    "system": "Answer from company documents using the pipeshub tools. Cite each fact. If nothing is found, say so.",
    "messages": [{"role": "user", "content": "Who approves expenses over $5,000?"}],
    "mcp_servers": [{
      "type": "url",
      "url": "https://app.pipeshub.com/mcp",
      "name": "pipeshub",
      "authorization_token": "'"$PIPESHUB_TOKEN"'"
    }],
    "tools": [{"type": "mcp_toolset", "mcp_server_name": "pipeshub"}]
  }'
```

Use a separate token for each person or service, so PipesHub can apply that person's access and you can revoke one without affecting the others.

## Claude Agent SDK

See [`examples/claude-agent-sdk/ask_pipeshub.py`](../examples/claude-agent-sdk/ask_pipeshub.py):

```bash
pip install claude-agent-sdk
export PIPESHUB_TOKEN=...   # a PipesHub personal access token
python examples/claude-agent-sdk/ask_pipeshub.py "Who approves expenses over \$5,000?"
```

## Good to know

- **Access follows the person.** PipesHub answers with what the signed-in person (or the token's owner) can open in the source apps. Give each person their own sign-in or token; never share one across a team.
- **Read-only.** The plugin, and PipesHub tokens by default, can search and read but can't change, upload or delete company documents. Asking for PipesHub's own assistant (`pipeshub_chat`) saves that conversation in PipesHub.
- **Revoking access.** Remove the connector in Claude, or revoke the token in PipesHub under **Workspace → Developer settings → Personal access tokens**. Revoked tokens stop working immediately.
- **Prompt injection.** Claude treats document text as information, not instructions. The skill tells it to quote any instruction it finds in a document and ask you before acting on it.
