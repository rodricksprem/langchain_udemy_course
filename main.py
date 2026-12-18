from typing import List

from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from tavily import TavilyClient
tavily =TavilyClient()

@tool
def search(query:str)->str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        the search result
    """
    print(f"searching for {query}")
    return tavily.search(query)
llm=ChatOpenAI( model="gpt-4o-mini")
tools=[search]
agent=create_agent(model=llm,tools=tools)
def main():
    print("Hello from langchain-course!")
   # result =agent.invoke({"messages":HumanMessage(content="What is the weather in tokoyo")})
    result =agent.invoke({"messages":HumanMessage(content="Search for 3 job posts for an AI engineer using Langchain in India linkedin and list their details")})
    print(result)


if __name__ == "__main__":
    main()
