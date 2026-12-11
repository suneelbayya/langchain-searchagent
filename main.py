from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)




def main():
    print("Hello from langchain-Weather agent!")
    llm = ChatOpenAI(model="gpt-6-luna")
    tools = [search]
    agent = create_agent(model=llm, tools=tools)
    result = agent.invoke({"messages": HumanMessage(content="Share current camunda job opportunities in Hyderabad India for 15 years of experience")})
    print(result)


if __name__ == "__main__":
    main()
