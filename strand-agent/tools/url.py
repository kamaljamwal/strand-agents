import requests
from strands import tool

@tool
def get_url_content(url: str) -> str:
    """
    Fetches the content of a URL and returns the first 500 characters.

    Args:
        url (str): The URL to fetch the content from.

    Returns:
        str: The first 500 characters of the URL's content, or an error message.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.text[:500]
    except requests.exceptions.RequestException as e:
        return f"An error occurred while fetching the URL: {e}"
