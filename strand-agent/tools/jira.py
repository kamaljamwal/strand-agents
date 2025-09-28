from strands import tool
from jira import JIRA
from config import settings

@tool
def get_jira_issue(issue_key: str) -> str:
    """
    Fetches details for a specific JIRA issue.

    Args:
        issue_key (str): The key of the JIRA issue (e.g., 'PROJ-123').

    Returns:
        str: A formatted string with the issue's details, or an error message.
    """
    try:
        if not all([settings.JIRA_SERVER, settings.JIRA_USERNAME, settings.JIRA_API_TOKEN]):
            return "Error: JIRA settings are not configured in your .env file."

        jira_client = JIRA(server=settings.JIRA_SERVER, basic_auth=(settings.JIRA_USERNAME, settings.JIRA_API_TOKEN))
        
        issue = jira_client.issue(issue_key)
        
        details = (
            f"Issue: {issue.key}\n"
            f"Summary: {issue.fields.summary}\n"
            f"Status: {issue.fields.status.name}\n"
            f"Assignee: {getattr(issue.fields.assignee, 'displayName', 'Unassigned')}\n"
            f"Description: {issue.fields.description}"
        )
        return details

    except Exception as e:
        return f"An error occurred while fetching the JIRA issue: {e}"
