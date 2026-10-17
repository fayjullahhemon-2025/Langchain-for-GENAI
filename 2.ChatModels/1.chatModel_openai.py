from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4',temperature='1.5'); #temperature er value 0 to 2 hoy.

prompt = "What is the capital of bd";

result = model.invoke(prompt);

print(result.content);