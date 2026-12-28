import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

load_dotenv()
tavily_client = TavilyClient()


@tool
def search(query: str) -> str:
    """
    Tool that searches over the internet using the Tavily API.
    Args:
        query (str): The search query.
    Return:
        The search results.

    """
    print(f"Searching for: {query}")
    return tavily_client.search(query)


llm = ChatOpenAI(model="gpt-5.4-mini")
tools = [search]
agent = create_agent(model=llm, tools=tools)


result = agent.invoke(
    {
        "messages": HumanMessage(
            content="Find me 3 DevOps posting jobs currenlty open in Puebla Mexico"
        )
    }
)

print(result)
