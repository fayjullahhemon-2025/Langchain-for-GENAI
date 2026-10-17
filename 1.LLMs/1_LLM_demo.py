from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv() #api access krbe

llm = OpenAI(model='gpt-3.5-turbo-instruct') #model access krbe
prompt = "What is the capital of bd" #je prompt dibo llm ke
result = llm.invoke(prompt) #llm er response ke result e store kortesi
print(result) #result print
