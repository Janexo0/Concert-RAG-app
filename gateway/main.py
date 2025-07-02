from fastapi import FastAPI, status, Depends, HTTPException, Request
import httpx
from fastapi.middleware.cors import CORSMiddleware
import models
from database import engine, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
import auth
from auth import get_current_user
from pydantic import BaseModel

app = FastAPI(title="Gateway Service")
app.include_router(auth.router)

INGEST_URL = "http://ingestion_service:8000"
RAG_URL = "http://rag_service:8000"

models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    question: str
    top_k: int = 1

@app.get("/", status_code=status.HTTP_200_OK)
async def user(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    return {"User": user}

@app.post("/ingest/")
async def ingest(request: Request):
    body = await request.json()
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{INGEST_URL}/ingest/", json=body)
    return response.json()

@app.post("/query/")
async def ask(request: QueryRequest):
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(f"{RAG_URL}/query/", json=request.model_dump())
    return response.json()
