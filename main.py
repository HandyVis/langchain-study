from dotenv import load_dotenv
from typing import List
from pydantic import BaseModel, Field
# import os

load_dotenv()


from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
# from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

# tabily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over internet
#     Args:
#         query: The query to search for
#     Returns:
#         The search result
#     """

#     print(f"searching for {query}")
#     # return "tokyo weather is sunny"
#     return tabily.search(query=query)

class Source(BaseModel):
    """Schema for a source used by the agent"""
    url: str = Field(description = "The URL of the source")

class AgentResponse (BaseModel):
    """Schema for agent response with answer and sources"""
    answer:str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(default_factory=list, description="List of sources used to generate the answer")

llm = ChatOpenAI(temperature=0, model="gpt-3")
# llm = ChatOllama(temperature=0, model="gemma3")

# tools = [search]
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from langchain-course!")
    information = """
        Oshi no Ko is a Japanese manga series by Aka Akasaka and Mengo Yokoyari about a doctor who is reincarnated as the son of his favorite idol, Ai Hoshino, after she is murdered, leading him and his twin sister to navigate the dark side of the entertainment industry. 
        The series, which began in 2020, explores themes of media exploitation, parasocial relationships, and revenge, and has been adapted into a popular anime. The manga concluded in November 2024. 
        """
  
    result = agent.invoke ({
        "messages": HumanMessage(content="searching for Tokyo weather now")
    })

    print(result)
    # chain = summary_prompt_template | llm
    # response = chain.invoke(input={"information": information})

    # print(response.content)

if __name__ == "__main__":
    main()
