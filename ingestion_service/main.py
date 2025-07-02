from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import uuid

app = FastAPI(title="Ingestion Service")

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
embedder = SentenceTransformer("all-MiniLM-L6-v2")

qdrant = QdrantClient(host="vector_db", port=6333)
COLLECTION_NAME = "concerts"

class ConcertDoc(BaseModel):
    title: str
    content: str

@app.on_event("startup")
def startup_event():
    from qdrant_client.http import models
    try:
        qdrant.get_collection(COLLECTION_NAME)
    except Exception:
        qdrant.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
        )


@app.post("/ingest/")
async def ingest_concert(doc: ConcertDoc):
    keywords = ["concert", "tour", "festival", "show", "event", "live", "performance", "band", "artist", "DJ", "playlist", "cover", "collaboration"]
    content_lower = doc.content.lower()

    if not any(keyword in content_lower for keyword in keywords):
        raise HTTPException(status_code=400, detail="Document does not appear to be related to concerts.")


    summary = summarizer(doc.content, max_length=60, min_length=15, do_sample=False)[0]['summary_text']
    embedding = embedder.encode(summary).tolist()
    point = PointStruct(
        id=str(uuid.uuid4()),
        vector=embedding,
        payload={"title": doc.title, "summary": summary, "content": doc.content}
    )
    qdrant.upsert(collection_name=COLLECTION_NAME, points=[point])
    return {"msg": "Ingested", "summary": summary}