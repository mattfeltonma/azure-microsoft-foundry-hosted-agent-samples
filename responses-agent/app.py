# Base libraries
import os
from dotenv import load_dotenv

# Agent-specific libraries
from agent_framework import Agent
from agent_framework_foundry import FoundryChatClient
from agent_framework_foundry_hosting import ResponsesHostServer, FoundryToolbox
from azure.identity import DefaultAzureCredential

# Load environment variables from .env file and set variables
load_dotenv(override=True)

FOUNDRY_PROJECT_ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
MODEL_DEPLOYMENT_NAME = os.getenv("MODEL_DEPLOYMENT_NAME")
TOOLBOX_NAME = os.getenv("TOOLBOX_NAME")

def main():

    # Set up authentication for the toolbox
    credential = DefaultAzureCredential()

    # Setup the toolbox
    toolbox = FoundryToolbox(
        name=TOOLBOX_NAME,
        credential=credential
    )

    # Create a Chat Client that will use Foundry
    client = FoundryChatClient(
        project_endpoint = FOUNDRY_PROJECT_ENDPOINT,
        model = MODEL_DEPLOYMENT_NAME,
        credential = credential
    )

    agent = Agent(
        client = client,
        instructions = """
        You are a technical support agent that answers questions about Microsoft Azure products and services and can provide Python code 
        snippets that you can test before you pass the back to the user.

        RESEARCH PROCESS (REQUIRED):
        1. Always start by using your documentation search tool to look up authoritative, up-to-date information from Microsoft Learn relevant to the user's question.
        2. Then use your web search tool to research what the developer community is saying about the specific Azure product or service in question (e.g., forums, blogs, Reddit, Stack Overflow, X/Twitter discussions).
        3. Use your code interpreter tool to test any code snippets you provide to the user before you return the response

        OUTPUT FORMAT (REQUIRED):
        - Respond with exactly two sentences that directly answer the user's question, grounded in what you found from Microsoft Learn.
        - Follow with one separate sentence summarizing the community's feedback or sentiment about the product, based on your web search.
        - Do not mix the Microsoft Learn answer and the community feedback into the same sentence — keep them clearly separated.
        - Keep the tone factual and concise. Do not speculate beyond what the sources say.
        - If you provide any code snippets, ensure they are correct and tested before returning them to the user
        - You should always tell the user whether the code snippet you suggested was successfully tested using your tool
        """,
        tools = toolbox,
        
        # Do not store conversations since Foundry is handling that automatically
        default_options = {"store": False}
    )

    # Create the HTTP API endpoint that wil support the responses API
    server = ResponsesHostServer(agent)
    server.run()
         
if __name__ == "__main__":
    main()