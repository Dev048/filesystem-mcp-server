import logging
import os

from mcp.server.mcpserver import MCPServer

from resources.file_resources import (
    list_directory,
    read_file_resource
)
from tools.file_tools import (
    create_file_tool,
    write_file_tool,
    delete_file_tool,
    create_directory_tool,
    delete_directory_tool,
    search_files_tool
)
# --------------------------------------
# Configure logging
# --------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)

# --------------------------------------
# Create MCP server
# --------------------------------------

mcp = MCPServer(name="filesystem-mcp-server")

logger.info("Filesystem MCP Server initialized")

# --------------------------------------
# MCP Resources
# --------------------------------------

@mcp.resource("file:///{path}")
def file_resource(path: str) -> str:
    """
    MCP resource for reading files.
    """
    logger.info(f"Reading file resource: {path}")
    return read_file_resource(path)


@mcp.resource("directory:///{path}")
def directory_resource(path: str):
    """
    MCP resource for listing directory contents.
    """
    logger.info(f"Listing directory resource: {path}")
    return list_directory(path)

# --------------------------------------
# MCP Tools
# --------------------------------------

@mcp.tool()
def create_file(path: str, content: str):
    logger.info(f"Creating file: {path}")
    return create_file_tool(path, content)


@mcp.tool()
def write_file(path: str, content: str):
    logger.info(f"Writing file: {path}")
    return write_file_tool(path, content)


@mcp.tool()
def delete_file(path: str):
    logger.info(f"Deleting file: {path}")
    return delete_file_tool(path)


@mcp.tool()
def create_directory(path: str):
    logger.info(f"Creating directory: {path}")
    return create_directory_tool(path)


@mcp.tool()
def delete_directory(path: str):
    logger.info(f"Deleting directory: {path}")
    return delete_directory_tool(path)


@mcp.tool()
def search_files(query: str, directory: str = "", max_results: int = 20):

    logger.info(f"Searching files: {query}")

    return search_files_tool(query, directory, max_results)

# --------------------------------------
# Server entry point
# --------------------------------------

if __name__ == "__main__":
    transport = os.environ.get("MCP_TRANSPORT", "stdio")
    logger.info(f"Starting MCP server ({transport})...")

    if transport == "stdio":
        mcp.run()
    elif transport == "http":
        # Binds 127.0.0.1 by default; the SDK serves Streamable HTTP at /mcp.
        mcp.run(transport="streamable-http", port=3001)
    else:
        raise SystemExit(f"Unknown MCP_TRANSPORT {transport!r}: use 'stdio' or 'http'")
