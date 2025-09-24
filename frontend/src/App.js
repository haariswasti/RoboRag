import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import { Send, Bot, User, BookOpen, Loader } from 'lucide-react';
import './App.css';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    const userMessage = {
      id: Date.now(),
      type: 'user',
      content: inputValue.trim(),
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);
    setError(null);

    try {
      const response = await axios.post(`${API_BASE_URL}/query`, {
        question: inputValue.trim(),
        top_k: 5
      });

      const assistantMessage = {
        id: Date.now() + 1,
        type: 'assistant',
        content: response.data.answer,
        sources: response.data.sources,
        timestamp: new Date()
      };

      setMessages(prev => [...prev, assistantMessage]);
    } catch (err) {
      console.error('Error querying RAG system:', err);
      setError('Sorry, there was an error processing your question. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const clearChat = () => {
    setMessages([]);
    setError(null);
  };

  return (
    <div className="container">
      <div className="header">
        <h1>🤖 RoboRag</h1>
        <p>Ask questions about robotics research and education</p>
      </div>

      <div className="chat-container">
        <div className="chat-header">
          <h2>Chat with RoboRag</h2>
          <p>Powered by RAG (Retrieval-Augmented Generation)</p>
        </div>

        <div className="messages">
          {messages.length === 0 && (
            <div className="welcome-message">
              <Bot size={48} style={{ marginBottom: '20px', opacity: 0.5 }} />
              <h3>Welcome to RoboRag!</h3>
              <p>Ask me anything about robotics, from basic concepts to advanced research topics.</p>
              <p style={{ marginTop: '10px', fontSize: '0.9rem' }}>
                Try asking: "What is robot kinematics?" or "How does machine learning work in robotics?"
              </p>
            </div>
          )}

          {messages.map((message) => (
            <div key={message.id} className={`message ${message.type}`}>
              <div className="message-bubble">
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
                  {message.type === 'user' ? <User size={16} /> : <Bot size={16} />}
                  <span style={{ fontWeight: '600', fontSize: '0.9rem' }}>
                    {message.type === 'user' ? 'You' : 'RoboRag'}
                  </span>
                </div>
                <div style={{ whiteSpace: 'pre-wrap' }}>{message.content}</div>
              </div>
              
              {message.sources && message.sources.length > 0 && (
                <div className="sources">
                  <h4>
                    <BookOpen size={14} style={{ marginRight: '5px', display: 'inline' }} />
                    Sources ({message.sources.length})
                  </h4>
                  {message.sources.map((source, index) => (
                    <div key={index} className="source-item">
                      <div className="source-title">{source.title}</div>
                      <div className="source-meta">
                        {source.source} • Similarity: {(source.similarity_score * 100).toFixed(1)}%
                      </div>
                      <div className="source-preview">{source.content_preview}</div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}

          {isLoading && (
            <div className="message assistant">
              <div className="message-bubble">
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
                  <Bot size={16} />
                  <span style={{ fontWeight: '600', fontSize: '0.9rem' }}>RoboRag</span>
                </div>
                <div className="loading">
                  <Loader className="spinner" size={16} />
                  Searching through robotics knowledge base...
                </div>
              </div>
            </div>
          )}

          {error && (
            <div className="error-message">
              {error}
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        <div className="input-container">
          <form onSubmit={handleSubmit} className="input-form">
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask a question about robotics..."
              className="input-field"
              disabled={isLoading}
            />
            <button
              type="submit"
              disabled={!inputValue.trim() || isLoading}
              className="send-button"
            >
              <Send size={18} />
              {isLoading ? 'Searching...' : 'Ask'}
            </button>
          </form>
          
          {messages.length > 0 && (
            <div style={{ textAlign: 'center', marginTop: '15px' }}>
              <button
                onClick={clearChat}
                style={{
                  background: 'none',
                  border: '1px solid #ddd',
                  color: '#666',
                  padding: '8px 16px',
                  borderRadius: '20px',
                  cursor: 'pointer',
                  fontSize: '0.9rem'
                }}
              >
                Clear Chat
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
