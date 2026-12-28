import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv()


llm = ChatOpenAI(model="gpt-5.4-mini")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


result = agent.invoke(
    {
        "messages": HumanMessage(
            content="Search for 3 DevOps posting jobs currenlty open in Puebla Mexico"
        )
    }
)

print(result)
