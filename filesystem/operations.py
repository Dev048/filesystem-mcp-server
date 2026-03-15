from pathlib import Path
from config import WORKSPACE_ROOT


class SecurityError(Exception):
    """
    Raised when a path tries to escape the workspace sandbox.
    """
    pass


def resolve_workspace_path(path: str) -> Path:
    """
    Resolve a user-provided path safely inside the workspace.
    """

    # Combine workspace root with the requested path
    combined_path = WORKSPACE_ROOT / path

    # Convert to absolute canonical path
    resolved_path = combined_path.resolve()

    # Security check: ensure path stays inside workspace
    if not str(resolved_path).startswith(str(WORKSPACE_ROOT)):
        raise SecurityError("Access outside the workspace is not allowed")

    return resolved_path

def read_file(path: str) -> str:
    """
    Read a file inside the workspace and return its contents.
    """

    file_path = resolve_workspace_path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if not file_path.is_file():
        raise IsADirectoryError(f"Expected a file but got directory: {path}")

    return file_path.read_text()


def write_file(path: str, content: str):
    """
    Create or overwrite a file inside the workspace.
    """

    file_path = resolve_workspace_path(path)

    # Ensure parent directory exists
    file_path.parent.mkdir(parents=True, exist_ok=True)

    file_path.write_text(content)


def delete_file(path: str):
    """
    Delete a file from the workspace.
    """

    file_path = resolve_workspace_path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if not file_path.is_file():
        raise IsADirectoryError(f"Expected a file but got directory: {path}")

    file_path.unlink()


def create_directory(path: str):
    """
    Create a directory inside the workspace.
    """

    dir_path = resolve_workspace_path(path)

    dir_path.mkdir(parents=True, exist_ok=True)


def delete_directory(path: str):
    """
    Delete an empty directory from the workspace.
    """

    dir_path = resolve_workspace_path(path)

    if not dir_path.exists():
        raise FileNotFoundError(f"Directory not found: {path}")

    if not dir_path.is_dir():
        raise NotADirectoryError(f"Expected a directory: {path}")

    dir_path.rmdir()

def search_files(query: str, directory: str = "", max_results: int = 20):
    """
    Search for files whose names contain the query string.
    """

    root = resolve_workspace_path(directory)

    if not root.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")

    results = []

    for path in root.rglob("*"):

        if path.is_file():

            if query.lower() in path.name.lower():

                relative_path = path.relative_to(WORKSPACE_ROOT)

                results.append(str(relative_path))

                if len(results) >= max_results:
                    break

    return results