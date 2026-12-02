from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
# from langchain.messages import HumanMessage,AIMessage
from tools import execute_query,get_schema
from langchain.agents import create_agent

load_dotenv()

tools=[execute_query,get_schema]
model=ChatOpenAI(model='gpt-6-luna')

agent=create_agent(
    model=model,
    tools=tools,
    system_prompt='you are a postgres sql expertUse toold if required '
)

response=agent.invoke({'messgaes':['What is apache spark']})
print(response[-1].text)