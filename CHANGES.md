# Changes on the `mcp-v2` branch

This branch brings the Filesystem MCP server up to date with the newest
version of the MCP protocol (2026-07-28), fixes a tool that was missing,
and lets the server be reached over the network as well as by being
launched directly. Each section below matches one git commit.

`test_client.py` and `mini_mcp_host.py` were deliberately left unchanged.

---

## 1. Upgraded the MCP library from 1.26.0 to 2.3.0

**What changed**

- `requirements.txt`: the `mcp` package is now pinned to `2.3.0`, the
  newest release, instead of `1.26.0`.
- `server.py`: the library renamed its main server class. `FastMCP` is now
  `MCPServer`, and it lives at `mcp.server.mcpserver` instead of
  `mcp.server.fastmcp`. Only the import line and the line that creates the
  server needed editing. The tools, resources and file-handling code are
  untouched.

**Why**

MCP is the protocol AI apps use to talk to this server. Its newest version
(dated 2026-07-28) changed how a conversation starts. Before, the client
and server had to "shake hands" first (an `initialize` message). Now every
request carries the information it needs, and there is a new
`server/discover` request a client can use to ask the server what it
supports. Version 1.26.0 of the library didn't know about any of this.
Version 2.3.0 does.

**Good to know**

- **Older clients still work.** The new library detects which protocol
  version a client is speaking and answers in kind. Clients that still use
  the old handshake (including the MCP Inspector and the two test scripts
  in this repo) are served the old way.
- **Stricter path checks on resources.** The library now rejects resource
  addresses (like `file:///...`) that contain `..`, an absolute path or a
  null byte before they ever reach our code. That adds a second layer on
  top of the server's own sandbox check.
- **Different error for a missing resource.** Asking for a file that
  doesn't exist now returns error code `-32602` instead of `0`.
- The library now brings in three new helper packages (`httpx2`,
  `mcp-types`, `opentelemetry-api`). They install automatically with
  `mcp` but aren't listed by name in `requirements.txt`.

---

## 2. Fixed the missing `search_files` tool

**What changed**

In `server.py`, the `search_files` tool was moved above the code that
starts the server. The tool itself works exactly as before.

**Why**

Python reads the file from top to bottom. The line that starts the server,
`mcp.run()`, keeps running until the server shuts down. `search_files` was
written *below* that line, so Python never reached it while the server was
running, and no client could ever see or use the tool. Now it is
registered along with the other five tools.

---

## 3. The server can now run over HTTP as well as stdio

**What changed**

In `server.py`, a setting called `MCP_TRANSPORT` (an environment variable)
now picks how clients connect:

| `MCP_TRANSPORT` | How clients connect |
|---|---|
| not set, or `stdio` | The client launches the server itself and talks to it through standard input/output. Same as before. |
| `http` | The server runs on its own and listens at `http://127.0.0.1:3001/mcp` using the protocol's "Streamable HTTP" method. |
| anything else | The server refuses to start and prints an error naming the two allowed values. |

**Why**

With stdio, only a program that launches the server can use it. HTTP lets
the server run once and accept connections from clients that can't launch
programs, or several clients one after another.

**Good to know**

- In HTTP mode the server only listens on `127.0.0.1`, so only programs on
  the same computer can reach it. That matters because this server can
  create and delete files. Opening it to other machines would need a
  deliberate change plus some form of authentication.
- A typo like `MCP_TRANSPORT=htp` stops the server with an error rather
  than quietly starting in stdio mode.

**How to run it**

```powershell
# stdio (default)
python server.py

# HTTP on port 3001
$env:MCP_TRANSPORT = "http"; python server.py
```

---

## How each change was checked

After every step, the MCP Inspector command-line tool asked the server for
its tool list (`tools/list`):

| After step | Transport | Tools returned |
|---|---|---|
| 1. Upgrade | stdio | `create_file`, `write_file`, `delete_file`, `create_directory`, `delete_directory` (no `search_files` yet, as expected) |
| 2. Fix | stdio | the same five plus `search_files` |
| 3. HTTP | HTTP on port 3001 and stdio | all six on both |

Extra checks:

- The two resource templates (`file:///{path}` and `directory:///{path}`)
  still register after the upgrade.
- A new-protocol `server/discover` request, sent by hand, gets a correct
  answer over both stdio and HTTP: the server reports supported version
  `2026-07-28` and its name. The Inspector still uses the old handshake, so
  without this check only the backward-compatible path would have been
  tested.
- `MCP_TRANSPORT=bogus` stops the server with the error message and exit
  code 1.

**Not checked:** `test_client.py` and `mini_mcp_host.py` were not run
against the new server. They still use the old protocol, and
`mini_mcp_host.py` sends a misnamed `initialized` message (the correct name
is `notifications/initialized`). Tool calls with real files were not
re-tested either. Only the tool lists and the discover request were.
