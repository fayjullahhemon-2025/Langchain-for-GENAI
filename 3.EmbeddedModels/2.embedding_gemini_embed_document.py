from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv() 

embedding = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    output_dimensionality=32
)
documents= [
    "My name is Emon",
    "I am 26 years old",
    "I have completed my graduate from UIU"
]
result = embedding.embed_documents(documents)
print(result)