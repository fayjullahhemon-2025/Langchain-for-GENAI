from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="RadixArk/Qwen4-35B-A3B-Dflash2",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)

result = model.invoke("what is the capital of BD")

print(result.content)
