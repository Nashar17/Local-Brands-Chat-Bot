#  GoNative AI Recommendation System

An intelligent product recommendation backend built using **FAISS, FastAPI, and LLMs (Ollama + Llama2)**.

This project implements a semantic search + constraint-aware recommendation pipeline that understands natural language queries like:

> "I want a black t-shirt under 300 EGP"

and returns relevant products with intelligent fallback handling.

---

##  Features

-  Semantic product search using FAISS
-  Query embedding using `nomic-embed-text`
-  LLM-generated recommendation responses using `llama2`
-  Price constraint detection (e.g., "under 300")
-  Structured category filtering
-  Automatic product URL generation
-  Clean modular architecture
-  FastAPI REST API

---

##  System Architecture

User Query  
⬇  
Embedding Model (`nomic-embed-text`)  
⬇  
FAISS Vector Search  
⬇  
Category Filtering  
⬇  
Price Filtering  
⬇  
Prompt Construction  
⬇  
LLM Generation (`llama2`)  
⬇  
Final Recommendation Response  

---

##  Project Structure

## 📂 Project Structure

```
LocalBrands_ChatBot/
│
├── data/
│   ├── products.index
│   ├── products_meta.json
│   └── clean_products.json
│
├── src/
│   ├── api/
│   │   └── main.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── retrieval/
│   │   └── faiss_retriever.py
│   │
│   ├── services/
│   │   └── recommendation_service.py
│   │
│   └── embeddings/
│       ├── embedding_model.py
│       ├── index_builder.py
│       └── run_build.py
│
├── scraper/
│   ├── scraper.py
│   └── cleaner.py
│
├── requirements.txt
└── README.md
```

##  Installation

### 1️ Clone the repository

bash
git clone <your-repo-link>
cd Go_Native_Project


### 2 Create Virtual Environment

python -m venv venv
venv\Scripts\activate

### 3 Install dependencies

pip install -r requirements.txt

### 4️ Install Ollama

Download from: https://ollama.com

Pull required models:

ollama pull nomic-embed-text
ollama pull llama2

### 5 Run the API

uvicorn src.api.main:app --reload

Open Swagger:
http://127.0.0.1:8000/docs

#### Example API Request

POST /recommend

{
  "query": "I want a t-shirt under 300"
}

####  Constraint Handling

Price Constraint:
If no products satisfy price condition:
"There are no products under 300 EGP. Here are the closest available options."


Category Constraint:
If requested category does not exist:
"Currently, we do not have dresses in our catalog."

####  Design Decisions

Why FAISS?
Efficient vector similarity search for scalable product retrieval.


Why Structured Metadata?
To ensure deterministic filtering for category and price constraints.


Why LLM After Retrieval?
To generate human-like shopping assistance instead of raw product lists.


#### Future Improvements

- Hybrid ranking (semantic + price score)
- Redis caching for frequent queries
- Docker containerization
- Deployment to cloud (Render / Railway / VPS)
- Conversation memory support
- Real-time product updates


👨‍💻 Author
Mohamed El-Nashar
