import subprocess
import json


class MCPClient:

    def __init__(self, command):
        self.process = subprocess.Popen(
            command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True
        )

        self.id_counter = 1

    def send_request(self, method, params=None):

        request = {
            "jsonrpc": "2.0",
            "id": self.id_counter,
            "method": method,
            "params": params or {}
        }

        self.id_counter += 1

        self.process.stdin.write(json.dumps(request) + "\n")
        self.process.stdin.flush()

        response = self.process.stdout.readline()

        return json.loads(response)
    
def initialize(client):

    response = client.send_request(
        "initialize",
        {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {
                "name": "mini-host",
                "version": "1.0"
            }
        }
    )

    print("INITIALIZE RESPONSE")
    print(response)

    # send initialized notification
    notification = {
        "jsonrpc": "2.0",
        "method": "initialized"
    }

    client.process.stdin.write(json.dumps(notification) + "\n")
    client.process.stdin.flush()

def list_tools(client):

    response = client.send_request("tools/list")

    print("\nTOOLS DISCOVERED")
    print(response)

    return response

def call_tool(client, name, arguments):

    response = client.send_request(
        "tools/call",
        {
            "name": name,
            "arguments": arguments
        }
    )

    print("\nTOOL RESPONSE")
    print(response)

if __name__ == "__main__":

    # launch filesystem MCP server
    client = MCPClient(["python", "server.py"])

    # initialize connection
    initialize(client)

    # discover tools
    list_tools(client)

    # call a tool
    call_tool(
        client,
        "create_file",
        {
            "path": "host_test.txt",
            "content": "Created by MCP Host"
        }
    )
