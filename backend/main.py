from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import uvicorn
import os
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import json

app = FastAPI(title="RoboRag API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for the RAG system
model = None
documents = []
embeddings = None

class QueryRequest(BaseModel):
    question: str
    top_k: int = 5

class QueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]
    query: str

def load_sample_documents():
    """Load sample robotics documents"""
    sample_docs = [
        {
            "id": 1,
            "title": "Introduction to Robotics",
            "content": "Robotics is an interdisciplinary field that integrates computer science and engineering. Robotics involves the design, construction, operation, and use of robots. The goal of robotics is to design machines that can help and assist humans in various tasks.",
            "source": "Robotics Fundamentals Textbook"
        },
        {
            "id": 2,
            "title": "Robot Kinematics",
            "content": "Robot kinematics is the study of motion in robotic systems without considering the forces that cause the motion. It deals with the relationship between joint variables and the position and orientation of the robot's end-effector.",
            "source": "Advanced Robotics Course Notes"
        },
        {
            "id": 3,
            "title": "Machine Learning in Robotics",
            "content": "Machine learning has revolutionized robotics by enabling robots to learn from data and improve their performance over time. Applications include computer vision, natural language processing, and autonomous navigation.",
            "source": "AI in Robotics Research Paper"
        },
        {
            "id": 4,
            "title": "Robot Control Systems",
            "content": "Robot control systems are responsible for executing the desired motions and tasks. They include feedback control, trajectory planning, and real-time decision making. Modern control systems often use PID controllers and advanced control algorithms.",
            "source": "Control Systems Engineering"
        },
        {
            "id": 5,
            "title": "Autonomous Navigation",
            "content": "Autonomous navigation allows robots to move through environments without human intervention. This involves path planning, obstacle avoidance, localization, and mapping. SLAM (Simultaneous Localization and Mapping) is a key technology in this area.",
            "source": "Mobile Robotics Research"
        },
        {
            "id": 6,
            "title": "Robot Sensors",
            "content": "Robots use various sensors to perceive their environment including cameras, LiDAR, IMUs, and tactile sensors. Sensor fusion techniques combine data from multiple sensors to create a comprehensive understanding of the robot's surroundings.",
            "source": "Sensor Technology in Robotics"
        },
        {
            "id": 7,
            "title": "Human-Robot Interaction",
            "content": "Human-robot interaction focuses on the design and implementation of interfaces that allow humans and robots to work together effectively. This includes natural language processing, gesture recognition, and collaborative robotics.",
            "source": "HRI Research Journal"
        },
        {
            "id": 8,
            "title": "Robot Programming",
            "content": "Robot programming involves creating software that controls robot behavior. This includes traditional programming languages, visual programming environments, and learning-based approaches that allow robots to acquire new skills.",
            "source": "Programming Robotics Systems"
        }
    ]
    return sample_docs

def initialize_rag_system():
    """Initialize the RAG system with embeddings"""
    global model, documents, embeddings
    
    print("Loading sentence transformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Loading sample documents...")
    documents = load_sample_documents()
    
    print("Creating embeddings...")
    texts = [doc["content"] for doc in documents]
    embeddings = model.encode(texts)
    
    print(f"RAG system initialized with {len(documents)} documents")

def retrieve_relevant_documents(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """Retrieve the most relevant documents for a query"""
    global model, documents, embeddings
    
    if model is None or embeddings is None:
        raise HTTPException(status_code=500, detail="RAG system not initialized")
    
    # Encode the query
    query_embedding = model.encode([query])
    
    # Calculate similarities
    similarities = cosine_similarity(query_embedding, embeddings)[0]
    
    # Get top-k most similar documents
    top_indices = np.argsort(similarities)[::-1][:top_k]
    
    results = []
    for idx in top_indices:
        doc = documents[idx].copy()
        doc['similarity_score'] = float(similarities[idx])
        results.append(doc)
    
    return results

def generate_answer(query: str, relevant_docs: List[Dict[str, Any]]) -> str:
    """Generate an answer based on the query and relevant documents"""
    if not relevant_docs:
        return "I couldn't find relevant information to answer your question."
    
    # Simple answer generation (in a real system, you'd use a language model)
    context = "\n\n".join([f"Source: {doc['source']}\n{doc['content']}" for doc in relevant_docs[:3]])
    
    answer = f"""Based on the available information, here's what I found:

{context}

This information comes from {len(relevant_docs)} relevant sources. The most relevant source has a similarity score of {relevant_docs[0]['similarity_score']:.3f}."""
    
    return answer

@app.on_event("startup")
async def startup_event():
    """Initialize the RAG system on startup"""
    initialize_rag_system()

@app.get("/")
async def root():
    return {"message": "RoboRag API is running!", "status": "healthy"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "documents_loaded": len(documents) if documents else 0}

@app.post("/query", response_model=QueryResponse)
async def query_rag(request: QueryRequest):
    """Query the RAG system"""
    try:
        # Retrieve relevant documents
        relevant_docs = retrieve_relevant_documents(request.question, request.top_k)
        
        # Generate answer
        answer = generate_answer(request.question, relevant_docs)
        
        # Prepare sources
        sources = [
            {
                "title": doc["title"],
                "source": doc["source"],
                "similarity_score": doc["similarity_score"],
                "content_preview": doc["content"][:200] + "..." if len(doc["content"]) > 200 else doc["content"]
            }
            for doc in relevant_docs
        ]
        
        return QueryResponse(
            answer=answer,
            sources=sources,
            query=request.question
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

@app.get("/documents")
async def get_documents():
    """Get all available documents"""
    return {"documents": documents}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
