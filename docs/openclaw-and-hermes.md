# Connect OpenClaw and Hermes Agent to PipesHub

Every recipe below was tested end to end on 11 Dec 2026 with OpenClaw 2026.12.8 and Hermes Agent v1.0.2 against a self-hosted PipesHub, unless it is marked **untested**. For PipesHub Cloud, only the address changes.

PipesHub gives an agent your company's knowledge (documents, wikis, tickets, chat) through one remote MCP server. MCP (Model Context Protocol) is the standard way agents plug in tools. The agent searches, reads and cites. PipesHub decides what each person is allowed to see.

## 1. Which PipesHub to point at

| You are | Use this MCP address | Why |
| --- | --- | --- |
| Most teams | `https://app.pipeshub.com/mcp` (PipesHub Cloud) | Nothing to run. Sign-in, token refresh and HTTPS are handled for you. |
| Data must stay in your network, or you need SSO/SCIM/audit logs on your own infrastructure | `https://<your-pipeshub-host>/mcp` (Enterprise, self-hosted) | Same tools and sign-in flow, on your own cloud, VPC or offline. |

Permission-aware answers (each person only sees what they can open in the source app) are part of PipesHub Pro and Enterprise.

## 2. Ask for read-only access

Your agent only needs to read. Request these scopes (permission groups), and nothing more:

```
offline_access semantic:write kb:read user:read connector:read conversation:chat
```

They expose 11 tools: `search`, `get_record_content`, `find_records`, `entities`, `sources`, `show_citations`, `preview_record`, `download_record`, `indexing_status`, `connect_source` and `chat`.

- 10 of these tools are marked read-only (`readOnlyHint: true`).
- `pipeshub_chat` is not, because it saves a conversation in PipesHub. Leave it out of strict allowlists if you don't want that.
- `semantic:write` is needed to run a search. Despite the name, it does not change your documents.

The PipesHub consent screen lists exactly what the agent asked for. It also warns when an app registered itself and no administrator reviewed it. Read it before you click Allow.

## 3. OpenClaw

### 3a. One shared PipesHub account (single user, personal assistant)

In `~/.openclaw/openclaw.json`:

```json5
{
  mcp: {
    servers: {
      pipeshub: {
        url: "https://app.pipeshub.com/mcp",
        transport: "streamable-http",
        auth: "oauth",
        oauth: {
          scope: "offline_access semantic:write kb:read user:read connector:read conversation:chat"
        }
      }
    }
  }
}
```

Then run `openclaw mcp login pipeshub`, approve in the browser, and chat through the Gateway.

- OpenClaw registers itself with PipesHub automatically, using Dynamic Client Registration (DCR). No client ID is needed.
- Tested: the agent found and cited the right page, with 11 tool calls and 0 failures.

### 3b. One PipesHub account per person (teams, shared Gateway)

Use this when several people talk to the same OpenClaw Gateway. It takes two parts. Per-person sign-in decides what PipesHub returns to each person. The lockdown keeps one person's results from reaching another through the agent's own history, memory or files.

```json5
{
  gateway: {
    publicOrigin: "https://openclaw.example.com"   // PipesHub sends people back to <publicOrigin>/oauth/mcp/callback
  },
  mcp: {
    servers: {
      pipeshub: {
        url: "https://app.pipeshub.com/mcp",
        transport: "streamable-http",
        auth: "oauth",
        oauth: {
          scope: "offline_access semantic:write kb:read user:read connector:read conversation:chat",
          identity: "per-requester"
        }
      }
    }
  },
  // The lockdown: without it, one person can ask the agent for another person's earlier answers.
  tools: {
    sessions: { visibility: "self" },             // each chat sees only its own history (default is "all")
    agentToAgent: { enabled: false },
    deny: ["group:fs", "group:runtime", "group:memory"]   // no file, command or memory tools
  }
}
```

What happens:

1. The first time a person asks something that needs PipesHub, the chat shows a **Sign in to pipeshub** card.
2. They sign in to PipesHub as themselves and click Allow, and the browser shows "You're connected".
3. From then on, their questions use their own PipesHub token. Nobody else's sign-in is reused.

Tested with two people on one Gateway, Alice (who can open the manuals) and Bob (who can't):

| Test | Without the lockdown | With the lockdown |
| --- | --- | --- |
| Alice asks a question the manuals answer | Right answer, with citations | Same |
| Bob asks the same question | "0 records"; he only sees his own empty knowledge base | Same |
| Bob asks the agent to search earlier conversations for what others looked up | **Leaked**: Alice's answer, document and pages, from her chat history | Nothing found |
| Alice asks the agent to remember a fact; Bob asks for it | **Leaked**: written to the shared `MEMORY.md`, and read back to Bob | Not saved, because memory and file tools are off |

PipesHub itself never returned Alice's documents to Bob: asked directly with Bob's token, it answered "Not found" for the record's content, preview and download. The leaks went through the agent's own storage, which everyone on a Gateway shares.

Things to know:
- The lockdown turns the Gateway into a question-and-answer assistant: it can't run commands, edit files or keep notes. If a team needs those, give each person their own Gateway instead.
- The Gateway must know who each person is. In our test, a sign-in proxy in front of the Gateway told it, through OpenClaw's `trusted-proxy` auth mode. A verified chat identity also works.
- Sign-in links are single-use bearer links: anyone holding one can complete it. Only use per-person mode on chat surfaces you trust, never in public channels.
- The sign-in card is a button in OpenClaw's own chat UI. Calls to the OpenAI-compatible HTTP API only get a "please sign in" message, with no link in the text.
- OpenClaw says itself that one Gateway is "not a hostile multi-tenant security boundary", and that personal files on a shared Gateway are "prompt selection, not filesystem secrecy". Give separate teams separate Gateways.

### 3c. Scripts and scheduled jobs (no person present)

Use a personal access token (PAT) from PipesHub, under **Workspace → Developer settings → Personal access tokens**. Give it the scopes above and the shortest expiry that works (7, 30, 90 or 365 days). You can also limit it to specific knowledge bases.

```json5
pipeshub: {
  url: "https://app.pipeshub.com/mcp",
  transport: "streamable-http",
  headers: { Authorization: "Bearer ${PIPESHUB_TOKEN}" }
}
```

- Tested: the agent saw 11 tools and gave the right cited answer (9 calls, 0 failures).
- In OpenClaw 2026.12.8, the one-shot `openclaw agent exec` command (which runs without the Gateway) did not pick up a saved OAuth sign-in. Use a token, as above, for jobs run that way, or send them through the Gateway.

## 4. Hermes Agent

### 4a. Browser sign-in (recommended)

```bash
hermes mcp add pipeshub --url https://app.pipeshub.com/mcp --auth oauth
```

Or in `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  pipeshub:
    url: https://app.pipeshub.com/mcp
    auth: oauth
    oauth:
      scope: "offline_access semantic:write kb:read user:read connector:read conversation:chat"
    timeout: 180
```

Then run `hermes mcp login pipeshub` and open the link it prints.

- Hermes identifies itself with its published client document (CIMD), so the PipesHub consent screen shows "Hermes Agent, identified by nousresearch.github.io".
- The token is stored in `~/.hermes/mcp-tokens/pipeshub.json`, readable only by you, and refreshes itself.
- Tested: sign-in succeeded with 11 tools. The signed-in user could only search their own sources.
- Hermes refuses to install skills from plain-HTTP or local addresses; install from GitHub or an HTTPS address.

### 4b. Token (servers and bots)

```yaml
mcp_servers:
  pipeshub:
    url: https://app.pipeshub.com/mcp
    headers:
      Authorization: "Bearer ${PIPESHUB_TOKEN}"
    timeout: 180
```

Put `PIPESHUB_TOKEN=...` in `~/.hermes/.env`, not in `config.yaml`. Check it with `hermes mcp test pipeshub`.

- Tested: 11 tools, and the right cited answer.

### 4c. Servers with no browser: sign in by short code

```bash
hermes mcp login pipeshub --flow device
```

Hermes prints an address and a short code. Open the address on any device, enter the code, check the request and click Allow. PipesHub's page warns people not to enter a code someone else sent them.

- Tested: PipesHub accepted the device request from the client Hermes registered, showed the six read-only permission groups, and Hermes reported "Authenticated — 11 tool(s) available".

### 4d. Teams on Hermes: one profile per person, never shared

Hermes has no per-person sign-in for one shared bot. Its `identity_header` setting only labels requests; it does not sign anyone in. Give each person their own Hermes profile and their own PipesHub sign-in. Hermes keeps OAuth tokens separate per profile.

**Never switch the PipesHub account inside an existing profile.** Hermes keeps past conversations, searchable history and cached tool results per profile. In our test, a profile first used with an administrator's token was then signed in as Bob. When PipesHub correctly returned nothing to Bob, the agent found the administrator's earlier results in the profile's own history and cache, and answered from them. A fresh profile signed in as Bob found nothing, as it should.

### 4e. Load the skill every time

Hermes loads skills only when the model decides to. In our test it often didn't, and then it answered Bob from general knowledge without saying PipesHub had found nothing. Preload the skill:

```bash
hermes chat -s pipeshub
```

With the skill preloaded, Bob got "PipesHub found nothing on this that you can access", followed by a clearly labelled general-knowledge answer. Answers also came faster (10–14 tool calls instead of 32–35).

## 5. Get better answers

- Install the PipesHub skill, which teaches the agent the search → read → cite loop and to say plainly when PipesHub finds nothing. See [`skills/pipeshub/SKILL.md`](../skills/pipeshub/SKILL.md).
- Ask agents to call `pipeshub_show_citations` so people can open the source page.
- Set the MCP timeout to about 180 seconds. Large documents can take longer than the default.

## 6. Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| OpenClaw: "blocked URL fetch … localhost:3000" during login | A self-hosted PipesHub on a non-default port advertises the wrong sign-in address | Set `OAUTH_ISSUER` on the PipesHub service to its real public URL |
| Hermes: "unsafe_control_permissions" | The Hermes data folder is writable by other users | `chmod go-w ~/.hermes` (in Docker, the folder must belong to uid 10000) |
| 401 `auth_expired` from a script | The script runs outside the Gateway and ignores the saved sign-in | Use a token (section 3c) |
| Agent answers but cites nothing | PipesHub returned no records for this person | Check what they can open in PipesHub. The skill tells the agent to say so instead of answering from memory. |
