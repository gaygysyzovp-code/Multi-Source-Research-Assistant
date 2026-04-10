import os
from dotenv import load_dotenv

# 1. Models and Tools
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults

# 2. Agent Logic (Specific to version 0.1.0)
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain import hub

load_dotenv()

def create_research_agent():
    # Setup the LLM using GitHub Token
    llm = ChatOpenAI(
        model="gpt-4o", 
        api_key=os.getenv("GITHUB_TOKEN"),
        base_url="https://models.inference.ai.azure.com"
    )

    # Setup the Search Tool
    tools = [TavilySearchResults(k=3)]

    # Get the prompt from the hub
    prompt = hub.pull("hwchase17/openai-functions-agent")

    # Construct the OpenAI Functions agent
    agent = create_openai_functions_agent(llm, tools, prompt)

    # Create the executor
    executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        verbose=True, 
        handle_parsing_errors=True
    )
    
    return executor

if __name__ == "__main__":
    # Quick terminal test
    agent = create_research_agent()
    print("Agent is ready!") 