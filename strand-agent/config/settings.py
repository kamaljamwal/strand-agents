import os
from dotenv import load_dotenv

# Load environment variables from a .env file in the project root
load_dotenv()

# JIRA Configuration
JIRA_SERVER = os.getenv("JIRA_SERVER")
JIRA_USERNAME = os.getenv("JIRA_USERNAME")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")

# AWS Configuration
AWS_PROFILE = os.getenv("AWS_PROFILE", "default")
TRANSCRIPTION_BUCKET = os.getenv("TRANSCRIPTION_BUCKET")
