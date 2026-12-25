# Hands-on: Using the Agile Studio MCP Server

A real example that uses the ideas from my other MCP notes. The goal was to add Agile Studio details (description, acceptance criteria, epic, story points, release) to my [CDH Work Recap](../CDH-Work-Recap/README.md).

---

## 1. Who plays which role (see *Host client Server roles.md*)
| Role | In this example |
|---|---|
| **Host** | Copilot CLI (the AI app I'm talking to) |
| **Client** | A small Python script (`as.py`) that speaks MCP over HTTP |
| **Server** | `https://agilestudio-mcp.pega.io`, Pega's Agile Studio MCP server |

The server sits in front of the Agile Studio REST API and exposes it as MCP **tools**.

---

## 2. Finding the server
1. Checked `~/.copilot/mcp-config.json`. Only `playwright` and `beefree docs` were configured, so Agile Studio wasn't set up.
2. Searched Pega's GitHub orgs and found `Pega-EngineeringSandbox/agilestudio-mcp` and an `agilestudio` skill that gives the server URL.

---

## 3. The request/response lifecycle (see *request response lifecycle.md*)
MCP uses **JSON-RPC 2.0**. There are three steps:

### Step 1: `initialize` (handshake)
```bash
curl -s -D - -X POST https://agilestudio-mcp.pega.io/ \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize",
       "params":{"protocolVersion":"2024-11-05","capabilities":{},
                 "clientInfo":{"name":"my-client","version":"1"}}}'
```
- The response **header** includes `mcp-session-id: <uuid>`. That is the session and must be sent on every later request.
- The response **body** shows `serverInfo` (`agile-studio-mcp-server`) and its `capabilities` (tools, prompts, resources).

### Step 2: `tools/list` (discovery)
```bash
-H "Mcp-Session-Id: <uuid>" -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```
This returned about 55 tools, for example:
- `get_user_story_by_id`, `get_bug_by_id`, `get_enhancement_by_id`, `get_task_by_id`
- `get_stories_for_epic`, `get_bugs_by_team`, `get_sprints_for_team`, `get_effort_summary_for_sprint`
- `get_pulse_for_case` (comments and activity feed)

Each tool has an **inputSchema**, which is how the AI knows what arguments to pass.

### Step 3: `tools/call` (do the work)
```bash
-H "Mcp-Session-Id: <uuid>" \
-d '{"jsonrpc":"2.0","id":3,"method":"tools/call",
     "params":{"name":"get_user_story_by_id","arguments":{"userStoryId":"US-613182"}}}'
```
The response may come back as **SSE** (`data: {...}` lines), which the client parses. Real result, trimmed:

| Field | Value |
|---|---|
| `pyLabel` | Treatment generation using brand voice |
| `pyDescription` | As a marketer, I want to select a Brand Voice for treatment generation… |
| `AcceptanceCriteriaList` | Tone replaced by brand voice dropdown; preview the prompt… |
| `EpicName` / `EpicID` | Smarter Content Generation with GenAI / EPIC-87606 |
| `StoryPoints` | 5 |
| `StoryOwner` | sumag@pegasystems.com |
| `pyStatusWork` | Resolved-Completed |

For a bug (`BUG-854914`), you also get `Category`, `pyDescription` (root cause), the release (`ProductVersionID`) and the effort logged.

---

## 4. Tools vs Resources vs Prompts (see *Tools vs Resources vs Prompts.md*)
This server mainly exposes **tools**, which are actions the AI chooses to call. It also advertises `prompts` and `resources` capabilities; running `prompts/list` and `resources/list` would show them.

---

## 5. Two ways to use it
**A. Raw JSON-RPC with curl or Python.** Good for learning and for bulk jobs, such as fetching all 250 of my work items at once.

**B. Register it in Copilot CLI** so the AI calls the tools directly. Add this to `~/.copilot/mcp-config.json`:
```json
"agile-studio": {
  "type": "http",
  "url": "https://agilestudio-mcp.pega.io/",
  "tools": ["*"]
}
```
Restart the CLI, then just ask: *"Get details of US-613182"*.

### Two Agile Studio MCP servers
| | Public helper server | Official server (the one I configured) |
|---|---|---|
| URL | `agilestudio-mcp.pega.io` | `agilestudio.pega.com/prweb/app/agilestudio/api/service/v1/mcp/@baseclass!AgileStudio` |
| Auth | None | **OAuth** (`oauthClientId`, `oauthPublicClient: true`), so you sign in through the browser |
| Access | Read-only lookups | Runs as **my user**, so it follows my permissions |

**Key lesson:** the host loads MCP servers **at startup**. After editing `mcp-config.json`, restart the CLI (or run `/mcp`) and finish the OAuth sign-in before the tools appear.

---

## 6. Gotchas I saw
- **The session ID is required.** Without the `Mcp-Session-Id` header, calls fail. If you get HTTP 400, start a new session.
- **Responses can be SSE instead of plain JSON.** Read the lines that start with `data:`.
- **Argument names vary between tools.** `get_bug_by_id` takes `id`, while `get_user_story_by_id` takes `userStoryId`. Always check the `inputSchema`.
- **Descriptions contain HTML** (`<p>…</p>`). Strip it before showing it.

## 7. Questions to test myself
1. Why does MCP need an `initialize` step before `tools/call`?
2. What is the difference between the session ID and the JSON-RPC `id`?
3. How does the AI host know which tool to pick for "show bugs in my sprint"?
4. When is calling the raw API better than registering the server in the host?
