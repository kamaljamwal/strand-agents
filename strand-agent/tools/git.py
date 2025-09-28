from strands import tool
from git import Repo

@tool
def clone_repository(repo_url: str, local_path: str) -> str:
    """
    Clones a Git repository from a URL to a local path.

    Args:
        repo_url (str): The URL of the Git repository to clone.
        local_path (str): The local directory where the repository will be cloned.

    Returns:
        str: A success message, or an error message if the clone fails.
    """
    try:
        Repo.clone_from(repo_url, local_path)
        return f"Successfully cloned {repo_url} to {local_path}"
    except Exception as e:
        return f"An error occurred while cloning the repository: {e}"
