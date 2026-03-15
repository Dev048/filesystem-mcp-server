from pathlib import Path

from filesystem.operations import resolve_workspace_path, read_file
from config import WORKSPACE_ROOT


def list_directory(path: str):
    """
    List files and directories inside a workspace directory.
    """

    dir_path = resolve_workspace_path(path)

    if not dir_path.exists():
        raise FileNotFoundError(f"Directory not found: {path}")

    if not dir_path.is_dir():
        raise NotADirectoryError(f"Expected directory: {path}")

    resources = []

    for item in dir_path.iterdir():

        relative_path = item.relative_to(WORKSPACE_ROOT)

        if item.is_dir():
            uri = f"directory:///{relative_path}"
        else:
            uri = f"file:///{relative_path}"

        resources.append(uri)

    return resources


def read_file_resource(path: str):
    """
    Read file contents for a file:// resource.
    """

    return read_file(path)