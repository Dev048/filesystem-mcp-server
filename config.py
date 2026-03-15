from pathlib import Path

# Root directory that the MCP server is allowed to access
WORKSPACE_ROOT = Path("/workspace").resolve()

# Maximum file size allowed when reading files (safety limit)
MAX_FILE_SIZE = 1024 * 1024  # 1 MB