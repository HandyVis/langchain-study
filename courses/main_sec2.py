from dotenv import load_dotenv

# import os

load_dotenv()


from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
# from langchain_core.prompts import PromptTemplate
# from langchain_ollama import ChatOllama

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """

    print(f"searching for {query}")
    return "tokyo weather is sunny"

llm = ChatOpenAI

def main():
    print("Hello from langchain-course!")
    information = """
        Oshi no Ko is a Japanese manga series by Aka Akasaka and Mengo Yokoyari about a doctor who is reincarnated as the son of his favorite idol, Ai Hoshino, after she is murdered, leading him and his twin sister to navigate the dark side of the entertainment industry. 
        The series, which began in 2020, explores themes of media exploitation, parasocial relationships, and revenge, and has been adapted into a popular anime. The manga concluded in November 2024. 
        """
    summary_template = """
        given the information {information}, I want you to reate:
        1. A short summary
        2. two interesting facts about it
        """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    # llm = ChatOpenAI(temperature=0, model="gpt-5")
    llm = ChatOllama(temperature=0, model="gemma3")

    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})

    print(response.content)

if __name__ == "__main__":
    main()
