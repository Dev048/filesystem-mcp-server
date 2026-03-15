import subprocess
import json
import sys

# Start the MCP server
process = subprocess.Popen(
    ["python", "server.py"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True
)


def send_rpc(message):
    process.stdin.write(json.dumps(message) + "\n")
    process.stdin.flush()

    response = process.stdout.readline()
    print("SERVER RESPONSE:", response)


# Initialize
send_rpc({
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {
            "name": "test-client",
            "version": "1.0"
        }
    }
})

# List tools
send_rpc({
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
})

# Call create_file tool
send_rpc({
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
        "name": "create_file",
        "arguments": {
            "path": "test.txt",
            "content": "Hello from MCP"
        }
    }
})