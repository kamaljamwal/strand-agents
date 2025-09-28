from strands import Agent
from tools.file_system import read_file, write_file, list_directory
from tools.git import clone_repository
from tools.jira import get_jira_issue
from tools.s3 import list_s3_objects
from tools.url import get_url_content
from tools.api import call_api_get
from tools.video import transcribe_video_from_s3

# Create an agent and provide it with our custom tools
agent = Agent(tools=[
    read_file,
    write_file,
    list_directory,
    clone_repository,
    get_jira_issue,
    list_s3_objects,
    get_url_content,
    call_api_get,
    transcribe_video_from_s3
])

def main():
    """Main entry point for the application."""
    print("Welcome to the Strand Agent! Type 'exit' to quit.")

    while True:
        prompt = input("> ")
        if prompt.lower() == 'exit':
            break
        
        # The agent will automatically select and use the appropriate tool
        # based on the natural language prompt. The final, reasoned answer
        # is streamed chunk by chunk.
        for chunk in agent(prompt):
            print(chunk, end="", flush=True)
        print("\n")

if __name__ == "__main__":
    main()
