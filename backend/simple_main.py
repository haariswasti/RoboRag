from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import uvicorn
import re

app = FastAPI(title="RoboRag API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    question: str
    top_k: int = 5

class QueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]
    query: str

# Sample robotics documents
documents = [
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

def simple_search(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """Simple keyword-based search"""
    query_lower = query.lower()
    results = []
    
    for doc in documents:
        score = 0
        content_lower = doc["content"].lower()
        title_lower = doc["title"].lower()
        
        # Count keyword matches
        for word in query_lower.split():
            if word in content_lower:
                score += content_lower.count(word)
            if word in title_lower:
                score += title_lower.count(word) * 2  # Title matches are weighted more
        
        if score > 0:
            doc_copy = doc.copy()
            doc_copy['similarity_score'] = min(score / 10, 1.0)  # Normalize score
            results.append(doc_copy)
    
    # Sort by score and return top_k
    results.sort(key=lambda x: x['similarity_score'], reverse=True)
    return results[:top_k]

def generate_answer(query: str, relevant_docs: List[Dict[str, Any]]) -> str:
    """Generate an answer based on the query and relevant documents"""
    if not relevant_docs:
        return "I couldn't find relevant information to answer your question about robotics."
    
    # Simple answer generation
    context = "\n\n".join([f"Source: {doc['source']}\n{doc['content']}" for doc in relevant_docs[:3]])
    
    answer = f"""Based on the available robotics knowledge base, here's what I found:

{context}

This information comes from {len(relevant_docs)} relevant sources. The most relevant source has a relevance score of {relevant_docs[0]['similarity_score']:.3f}."""
    
    return answer

@app.get("/")
async def root():
    return {"message": "RoboRag API is running!", "status": "healthy"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "documents_loaded": len(documents)}

@app.post("/query", response_model=QueryResponse)
async def query_rag(request: QueryRequest):
    """Query the RAG system"""
    try:
        # Retrieve relevant documents
        relevant_docs = simple_search(request.question, request.top_k)
        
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
