import os
from typing import List
from strands import tool

@tool
def read_file(path: str) -> str:
    """
    Reads the content of a file at the given path.

    Args:
        path (str): The full path to the file to be read.

    Returns:
        str: The content of the file, or an error message if it fails.
    """
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: File not found at {path}"
    except Exception as e:
        return f"An error occurred while reading the file: {e}"

@tool
def write_file(path: str, content: str) -> str:
    """
    Writes content to a file at the given path. Overwrites the file if it exists.

    Args:
        path (str): The full path to the file to be written.
        content (str): The content to write to the file.

    Returns:
        str: A success message, or an error message if it fails.
    """
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote to {path}"
    except Exception as e:
        return f"An error occurred while writing the file: {e}"

@tool
def list_directory(path: str) -> List[str]:
    """
    Lists the contents of a directory at the given path.

    Args:
        path (str): The full path to the directory to be listed.

    Returns:
        List[str]: A list of files and directories, or an error message.
    """
    try:
        return os.listdir(path)
    except FileNotFoundError:
        return [f"Error: Directory not found at {path}"]
    except Exception as e:
        return [f"An error occurred while listing the directory: {e}"]
