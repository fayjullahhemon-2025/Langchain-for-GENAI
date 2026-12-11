# LangChain for GenAI

A hands-on learning repository exploring **LangChain** and **Generative AI** concepts in Python—from working with LLMs and Chat Models to generating Text Embeddings and performing semantic similarity search.

---

## Repository Structure

```text
Langchain-for-GENAI/
├── 1.LLMs/               # Working with foundational Large Language Models
├── 2.ChatModels/         # Conversational models and chat-based prompting
├── 3.EmbeddedModels/     # Text embeddings & cosine similarity search
│   └── 3.similarity.py   # Semantic document retrieval using Gemini embeddings
├── .gitignore
└── requirements.txt
```

---

## What's Covered So Far

### 1. LLMs (`1.LLMs/`)
* Basics of initializing and interacting with Large Language Models using LangChain.

### 2. Chat Models (`2.ChatModels/`)
* Exploring conversational AI interfaces and structured chat interactions.

### 3. Embedding Models & Semantic Search (`3.EmbeddedModels/`)
* **`embed_query()` & `embed_documents()`:** Converting single queries and lists of documents into numerical vector representations using `GoogleGenerativeAIEmbeddings` (`models/gemini-embedding-001`).
* **Output Dimensionality:** Experimenting with vector dimensions (`output_dimensionality=32` and `300`) to observe vector size and representation.
* **Cosine Similarity Search (`3.similarity.py`):** Computing `cosine_similarity` between a query vector and document vectors using `scikit-learn` to retrieve the most semantically relevant document—a core building block of **RAG (Retrieval-Augmented Generation)**.

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/fayjullahhemon-2025/Langchain-for-GENAI.git
cd Langchain-for-GENAI
```

### 2. Create and Activate a Virtual Environment
```bash
python -m venv venv
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory and add your API key(s):
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 5. Run the Similarity Search Example
```bash
python 3.EmbeddedModels/3.similarity.py
```

---

## Tech Stack
* **Python**
* **LangChain** (`langchain-google-genai`)
* **Google Gemini Embeddings** (`models/gemini-embedding-001`)
* **scikit-learn** (`cosine_similarity`)
* **python-dotenv**

---

## Next Steps
* [ ] Vector Databases (FAISS / Chroma)
* [ ] Document Loaders & Text Splitters
* [ ] End-to-End Retrieval-Augmented Generation (RAG) Pipeline