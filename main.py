from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
# from langchain.messages import HumanMessage,AIMessage
from tools import execute_query,get_schema

load_dotenv()

model=ChatOpenAI(model='gpt-6-luna')
schema=get_schema()


while True:
    user_input=input('Tell me your question, type exit to off:: ')
    if user_input=='exit':
        break
    prompt=f"""
        Give me a postgres compatible sql for the given question and given schema. Give me only Sql:
        question :{user_input}
        schema:{schema}
     """
    response=model.invoke(input=prompt)
    result=execute_query(response.txt)
    print(response.text)
    print(result)