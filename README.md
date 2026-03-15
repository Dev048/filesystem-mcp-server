# Filesystem MCP Server

A secure filesystem server implementing the Model Context Protocol (MCP) that allows AI systems to safely interact with local files through structured tools and resources.

This project demonstrates how to build a capability-based filesystem interface for AI agents with strong sandbox security and a clean layered architecture.

The server exposes filesystem capabilities such as file creation, modification, deletion, directory management, and recursive search while restricting all operations to a secure workspace.

---

# Project Goal

The goal of this project is to build a **secure MCP server** that exposes controlled filesystem access to AI systems.

The server demonstrates:

• MCP server architecture
• MCP tools and resources
• sandboxed filesystem security
• capability-based interfaces for AI agents
• clean layered system design

---

# Security Model

Filesystem access is restricted to a sandbox directory:

```
/workspace
```

All filesystem paths pass through a security validation layer:

```
resolve_workspace_path()
```

The resolver ensures:

```
resolved_path.startswith(WORKSPACE_ROOT)
```

This prevents directory traversal attacks such as:

```
../../etc/passwd
```

Only files within the sandbox workspace can be accessed.

### Potential Future Security Improvements

• blocked sensitive filenames (`.env`, `secrets.json`)
• extension allowlists
• directory allowlists
• content scanning

---

# Architecture

The system follows a layered architecture that separates MCP communication, capability exposure, application logic, and security controls.

```mermaid
flowchart TD

A[MCP Client / AI Agent]

A --> B[MCP Server]

B --> C[Tools Layer]
B --> D[Resources Layer]

C --> E[Filesystem Operations]
D --> E

E --> F[Security Sandbox]

F --> G[Operating System Filesystem]
```

---

# Architecture Layers

### MCP Layer

Handles protocol communication.

**server.py**

Responsibilities:

• start MCP runtime
• register tools
• register resources

---

### Capability Layer

Defines the capability surface exposed to AI systems.

**tools/**
Implements MCP tools.

**resources/**
Implements MCP resources.

---

### Application Logic

Implements the actual filesystem functionality.

**filesystem/operations.py**

Provides:

• secure path resolution
• file reading and writing
• directory management
• recursive search

---

### Security Layer

Ensures all filesystem access stays inside the sandbox workspace.

All paths must pass through:

```
resolve_workspace_path()
```

---

### Operating System

The underlying OS filesystem accessed through the secure sandbox layer.

---

# Project Structure

filesystem-mcp-server/

server.py
config.py

filesystem/
operations.py

resources/
file_resources.py

tools/
file_tools.py

mini_mcp_host.py
test_client.py

README.md
requirements.txt
.gitignore
LICENSE

---

# Current Capabilities

The server exposes functionality through **MCP resources** and **MCP tools**.

---

## Resources

Resources provide structured access to filesystem data.

### File Resource

```
file:///{path}
```

Returns the contents of a file.

---

### Directory Resource

```
directory:///{path}
```

Returns the contents of a directory.

---

## Tools

Tools allow AI systems to perform filesystem actions.

```
create_file(path, content)
write_file(path, content)
delete_file(path)

create_directory(path)
delete_directory(path)

search_files(query, directory?, max_results?)
```

The `search_files` tool recursively scans files inside the workspace directory.

---

# Running the Server

Clone the repository:

```
git clone https://github.com/Dev048/filesystem-mcp-server.git
```

Install dependencies:

```
pip install -r requirements.txt
```

Start the MCP server:

```
python server.py
```

---

# Host Testing

A small host and test client are included to simulate how an AI system interacts with the MCP server.

Components:

**mini_mcp_host.py**
Simulates an MCP host runtime.

**test_client.py**
Demonstrates how an AI client interacts with the server.

Host responsibilities include:

• launching the MCP server
• initializing the MCP session
• discovering tools via `tools/list`
• invoking tools via `tools/call`

---

# Use Cases

AI agent filesystem access
local document retrieval for LLM workflows
tool-based AI systems
sandboxed file interaction for AI agents

---

# License

This project is released under the MIT License.
