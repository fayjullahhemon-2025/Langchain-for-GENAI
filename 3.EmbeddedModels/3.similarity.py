from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
load_dotenv()  

embedding = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    output_dimensionality=300
)
documents= [
    "Emon is a student of cse department",
    "Emon is 26 years old",
    "Emon has completed his graduation from UIU on June 28,2026"
]
query = "When emon completed his graduation?"

doc_embedding = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

scores=cosine_similarity([query_embedding],doc_embedding)[0]
index,score = sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]
print(query)
print(documents[index])
