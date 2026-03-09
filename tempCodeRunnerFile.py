 ChatOpenAI(temperature=0, model="gpt-5")
llm = ChatOllama(temperature=0, model="gemma3")

tools = [search]
agent = create_agent(model=llm, tools=tools)
