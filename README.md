# 🎵 ConcertRAG – Microservice App for Managing and Querying Tour Documents with RAG

**ConcertRAG** is a microservices-based demo application that enables users to add, store, and query information about concerts using **Retrieval-Augmented Generation (RAG)**. The project is built to showcase full-stack skills, including backend architecture, vector databases, and NLP integration.

---

## 🧩 Microservices Overview

The backend is composed of three main FastAPI microservices, with a separate React frontend:

### 🔐 Gateway Service
- Acts as the entry point for the application.
- Handles authentication and routes requests to appropriate backend services.
- Communicates with other services via HTTP.

### 📥 Ingestion Service
- Validates incoming documents to ensure they are relevant to the concert tour domain by checking for domain-specific keywords.

-Generates a concise summary of the document content if it passes validation.

- Converts the summary into an embedding and stores it in a Qdrant vector database for efficient retrieval in a Retrieval       Augmented Generation (RAG) system.

- Returns the generated summary as a confirmation of successful ingestion.

### 🧠 RAG Service
- Accepts natural language questions related to concert information.

- Uses vector embeddings to retrieve relevant document summaries from the Qdrant database.

- Generates precise and context-aware answers grounded strictly in the retrieved documents using a language model.

- Returns both the generated answer and the source context to the user.
---

## 🖼️ Frontend

- Built with **React + Vite**.
- Allows users to register/login, add concerts, and query the system.

---

## 🛠️ Technologies Used

- **Python + FastAPI** – backend microservices
- **React + Vite** – frontend
- **Qdrant** – vector database for semantic search
- **SQLite** – stores user and auth data
- **Docker / Docker Compose** – containerized backend deployment
- **transformers (`TinyLlama`)** – language model for generating answers
- **sentence-transformers** – embedding service for semantic search

---