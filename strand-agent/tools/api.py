import requests
import json
from strands import tool
from typing import Dict, Optional

@tool
def call_api_get(url: str, params: Optional[Dict] = None, headers: Optional[Dict] = None) -> str:
    """
    Makes a GET request to a specified API endpoint.

    Args:
        url (str): The URL of the API endpoint.
        params (Optional[Dict]): A dictionary of query parameters to include in the request.
        headers (Optional[Dict]): A dictionary of headers to include in the request.

    Returns:
        str: The JSON response from the API as a string, or an error message.
    """
    try:
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"An error occurred while calling the API: {e}"
    except json.JSONDecodeError:
        return "Error: Failed to decode the API response as JSON."
