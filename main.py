from dotenv import load_dotenv
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

# tavily = TavilyClient()




load_dotenv()


######### This is custom search tool that i have wrote ###########
# @tool
# def search(query : str):
#     """
#     Tool that searches over internet
#     Args:
#         query: The query to searche for
#     Returns:
#         The search result
#     """
#     print(f"Searching for {query}")
#     return tavily.search(query=query)


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
# tools = [search]
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain!")
    result = agent.invoke({"messages":HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the banglore area on linkedin and list their details?")})
    print(result)


if __name__ == "__main__":
    main()
