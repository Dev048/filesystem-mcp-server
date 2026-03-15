from filesystem.operations import (
    write_file,
    delete_file,
    create_directory,
    delete_directory,
    search_files
)


def create_file_tool(path: str, content: str):
    """
    Create a new file with given content.
    """

    write_file(path, content)

    return {
        "status": "success",
        "message": f"File created: {path}"
    }


def write_file_tool(path: str, content: str):
    """
    Overwrite an existing file.
    """

    write_file(path, content)

    return {
        "status": "success",
        "message": f"File written: {path}"
    }


def delete_file_tool(path: str):
    """
    Delete a file.
    """

    delete_file(path)

    return {
        "status": "success",
        "message": f"File deleted: {path}"
    }


def create_directory_tool(path: str):
    """
    Create a directory.
    """

    create_directory(path)

    return {
        "status": "success",
        "message": f"Directory created: {path}"
    }


def delete_directory_tool(path: str):
    """
    Delete a directory.
    """

    delete_directory(path)

    return {
        "status": "success",
        "message": f"Directory deleted: {path}"
    }

def search_files_tool(query: str, directory: str = "", max_results: int = 20):

    results = search_files(query, directory, max_results)

    return {
        "results": results,
        "count": len(results)
    }