# RoboRag - Quick Start Guide

A functional RAG (Retrieval-Augmented Generation) system for robotics research and education with a beautiful web interface.

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Make the script executable and run
chmod +x run.sh
./run.sh
```

### Option 2: Manual Setup

#### Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

#### Frontend Setup (in a new terminal)
```bash
cd frontend
npm install
npm start
```

### Option 3: Docker Setup
```bash
docker-compose up --build
```

## 🌐 Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 🎯 Features

- **Interactive Chat Interface**: Beautiful, responsive chat UI
- **Semantic Search**: Advanced document retrieval using sentence transformers
- **Source Citations**: See exactly where information comes from
- **Real-time Responses**: Fast query processing with loading indicators
- **Sample Knowledge Base**: Pre-loaded with robotics research content

## 📚 Sample Questions to Try

- "What is robot kinematics?"
- "How does machine learning work in robotics?"
- "What are the different types of robot sensors?"
- "Explain autonomous navigation in robots"
- "What is human-robot interaction?"

## 🏗️ Architecture

- **Backend**: FastAPI with sentence-transformers for embeddings
- **Frontend**: React with modern UI components
- **RAG System**: Cosine similarity search with source tracking
- **Knowledge Base**: 8 sample robotics documents covering various topics

## 🔧 Customization

### Adding New Documents
Edit `backend/main.py` and add documents to the `load_sample_documents()` function.

### Modifying the UI
The frontend is built with React and styled with CSS. Main files:
- `frontend/src/App.js` - Main chat component
- `frontend/src/index.css` - Styling
- `frontend/src/App.css` - Additional styles

### API Endpoints
- `POST /query` - Query the RAG system
- `GET /documents` - List all documents
- `GET /health` - Health check

## 🐛 Troubleshooting

### Backend Issues
- Ensure Python 3.8+ is installed
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify the backend is running on port 8000

### Frontend Issues
- Ensure Node.js 16+ is installed
- Check that dependencies are installed: `npm install`
- Verify the frontend is running on port 3000
- Check browser console for errors

### Connection Issues
- Ensure both backend and frontend are running
- Check that CORS is properly configured
- Verify API URL in frontend configuration

## 📝 Next Steps

This is a basic RAG system. For production use, consider:

1. **Enhanced Language Model**: Integrate with GPT or similar for better answer generation
2. **Vector Database**: Use Chroma, Pinecone, or Weaviate for better scalability
3. **Authentication**: Add user management and access control
4. **More Documents**: Expand the knowledge base with more robotics content
5. **Advanced Search**: Implement hybrid search (semantic + keyword)
6. **Analytics**: Add usage tracking and performance monitoring

## 🤝 Contributing

Feel free to extend this system with additional features, better UI components, or more sophisticated RAG capabilities!
