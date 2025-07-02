from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.http.models import Filter, FieldCondition, MatchValue
from transformers import pipeline
from typing import List

app = FastAPI(title="RAG Service")

embedder = SentenceTransformer("all-MiniLM-L6-v2")

qdrant = QdrantClient(host="vector_db", port=6333)
COLLECTION_NAME = "concerts"

generator = pipeline("text-generation", model="TinyLlama/TinyLlama-1.1B-Chat-v1.0")

class QueryRequest(BaseModel):
    question: str
    top_k: int = 1

class QueryResponse(BaseModel):
    question: str
    answer: str
    context: List[str]

@app.post("/query/", response_model=QueryResponse)
def query_rag(req: QueryRequest):
    question_embedding = embedder.encode(req.question).tolist()
    search_result = qdrant.search(
        collection_name=COLLECTION_NAME,
        query_vector=question_embedding,
        limit=req.top_k,
    )
    if not search_result:
        raise HTTPException(status_code=404, detail="No relevant documents found.")
    context = [hit.payload.get("summary", "") for hit in search_result]
    prompt = (
        f"Context:\n" +
        "\n".join(context) +
        f"\n\nQuestion: {req.question}\nAnswer:"
    )
    answer = generator(prompt, max_length=128, num_return_sequences=1)[0]["generated_text"].split("Answer:")[-1].strip()
    return QueryResponse(question=req.question, answer=answer, context=context)