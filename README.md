# Modern RAG Step 2 (2025) 🚀

A modernized full-stack RAG application with React 19, Tailwind CSS v4, and enhanced backend integration.

## 🎯 Overview

This is the 2025 modernized version of RAG Step 2, which enhances the backend with RunnableParallel patterns and adds a React frontend template with Tailwind CSS. This version uses the latest stable technologies while maintaining educational simplicity.

### What This Project Does

- **Backend**: Enhanced RAG chain using RunnableParallel syntax that returns both answers and source documents
- **Frontend**: Modern React 19 + Tailwind CSS v4 template showing the UI structure (static template)
- **Integration**: Structured API responses for better frontend-backend communication

**Note**: This is a template/skeleton showing the UI structure. It does not include real chat functionality - that's intentional to keep it simple for learning.

## 🔥 Modern Technologies (2025)

### Backend
- **Python 3.13.3** - Latest stable with 15% performance boost
- **Poetry 2.1.4** - Modern dependency management  
- **FastAPI 0.115.0** - Latest FastAPI with enhanced features
- **LangChain OpenAI 0.2.0** - Modern LangChain integration
- **gpt-4o-mini** - Cost-effective model (67x cheaper than GPT-4)
- **text-embedding-3-small** - Modern embeddings (5x cheaper)

### Frontend
- **React 19.0.0** - Latest stable React with performance improvements
- **Tailwind CSS 4.0.0** - 5x faster builds, modern CSS features
- **TypeScript 5.9.2** - Latest stable with better Node.js integration
- **Node.js 24.x** - Latest LTS with native TypeScript support

## 📁 Project Structure

```
v2-modern-step2/
├── app/                        # Backend application
│   ├── server.py              # FastAPI server with enhanced endpoints
│   ├── rag_chain.py           # Enhanced RAG chain with RunnableParallel
│   └── __init__.py
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── App.tsx            # Main React component (static template)
│   │   ├── index.tsx          # React 19 entry point
│   │   └── index.css          # Tailwind CSS imports
│   ├── public/
│   │   └── index.html         # HTML template
│   ├── package.json           # Modern frontend dependencies
│   └── tailwind.config.js     # Tailwind CSS v4 configuration
├── rag-data-loader/           # Document processing
│   └── rag_load_and_process.py
├── pdf-documents/             # Sample PDF documents
├── pyproject.toml             # Backend dependencies
├── .env.template              # Environment configuration template
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.13.3** (recommend using pyenv)
- **Node.js 24.x** (Latest LTS)
- **PostgreSQL** with PGVector extension
- **OpenAI API Key**

### 1. Backend Setup

```bash
# Clone/navigate to the project
cd v2-modern-step2

# Set up Python environment
pyenv virtualenv 3.13.3 rag-step2-env
pyenv activate rag-step2-env

# Install Poetry and dependencies
pip install poetry==2.1.4
poetry install

# Configure environment
cp .env.template .env
# Edit .env with your OpenAI API key and database settings

# Set up database (if not already done)
createdb database164
psql database164 -c "CREATE EXTENSION vector;"

# Load documents
cd rag-data-loader
poetry run python rag_load_and_process.py
cd ..

# Start backend
poetry run uvicorn app.server:app --reload --port 8000
```

Backend will be available at: **http://localhost:8000**

### 2. Frontend Setup

```bash
# In a new terminal, navigate to frontend
cd v2-modern-step2/frontend

# Install dependencies (React 19, Tailwind v4, etc.)
npm install

# Start frontend development server
npm start
```

Frontend will be available at: **http://localhost:3000**

## 🧪 Testing the Application

### Backend API (http://localhost:8000)
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Query Endpoint**: POST http://localhost:8000/query

Example API request:
```bash
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{"question": "What is this document about?"}'
```

### Frontend Template (http://localhost:3000)
- View the modern UI template built with React 19 and Tailwind CSS v4
- This is a static template showing the structure - no real functionality yet
- Demonstrates modern styling and layout patterns

## 📊 Key Improvements from 2024 Version

### Backend Enhancements
- **RunnableParallel Syntax**: Modern LCEL patterns instead of dictionary syntax
- **Structured Responses**: Returns both answer and source documents as JSON
- **Cost Optimization**: ~95% cost reduction using modern AI models
- **Enhanced Error Handling**: Better debugging and error reporting

### Frontend Modernization
- **React 19**: Latest stable version with improved performance
- **Tailwind v4**: 5x faster builds and 100x faster incremental builds
- **TypeScript 5.9.2**: Better Node.js integration and error reporting
- **Modern Dependencies**: All packages updated to 2025 versions

### Development Experience
- **Faster Builds**: Significant improvement in development speed
- **Better Tooling**: Modern IDE support and development workflow
- **Future-Proof**: Using actively maintained technologies

## 🔧 Configuration

### Environment Variables (.env)
```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration  
DATABASE_URL=postgresql+psycopg://postgres@localhost:5432/database164

# Optional: LangSmith for monitoring
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key_here
```

### Tailwind CSS Configuration
The project uses Tailwind CSS v4 with default configuration:
```javascript
module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

## 📚 Educational Resources

This project includes comprehensive educational materials:

### Jupyter Notebooks
- **nbv2-part2a-setup.ipynb** - Complete setup guide for the modern stack
- **nbv2-part2b-changes.ipynb** - Detailed explanation of what changed and why

### Key Learning Outcomes
- Modern React 19 development with TypeScript
- Tailwind CSS v4 features and performance benefits  
- Full-stack integration patterns (2025)
- RunnableParallel patterns in LangChain
- Cost-effective AI model selection
- Modern Python development with Poetry

## 🏗️ Architecture

### Backend Flow
```
Question → RunnableParallel → Context + Question → RunnableParallel → Answer + Docs
```

### Frontend Structure
```
React 19 App → Static Template → Tailwind CSS v4 Styling
```

### API Integration
```
Frontend Template → FastAPI Backend → Enhanced RAG Chain → Structured JSON Response
```

## 💰 Cost Analysis

Using modern AI models provides significant cost savings:

| Model Type | 2024 Approach | 2025 Approach | Savings |
|------------|---------------|---------------|---------|
| **Embeddings** | text-embedding-ada-002 | text-embedding-3-small | **80%** |
| **LLM** | gpt-4-1106-preview | gpt-4o-mini | **98%** |
| **Overall** | ~$240/month | ~$4.50/month | **98%** |

*Based on 100 queries/day scenario*

## 🚦 Development Workflow

### Starting Development
```bash
# Terminal 1: Backend
cd v2-modern-step2
poetry run uvicorn app.server:app --reload

# Terminal 2: Frontend  
cd v2-modern-step2/frontend
npm start
```

### Making Changes
- Backend changes trigger automatic reload (--reload flag)
- Frontend changes trigger hot-reload (React development server)
- Tailwind CSS changes are processed instantly with v4's performance improvements

## ⚡ Performance

### Build Performance
- **Tailwind v4**: 5x faster full builds, 100x faster incremental builds
- **React 19**: Improved rendering performance
- **TypeScript 5.9.2**: Faster compilation times
- **Node.js 24**: Overall better runtime performance

### Runtime Performance
- **Modern AI Models**: Faster response times
- **Enhanced Backend**: Better structured data flow
- **Optimized Frontend**: React 19 rendering improvements

## 🔍 Troubleshooting

### Common Issues

#### Frontend Build Issues
```bash
# Clear npm cache
npm cache clean --force
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

#### Backend Connection Issues
```bash
# Check Python environment
which python
python --version  # Should be 3.13.3

# Verify Poetry installation
poetry --version   # Should be 2.1.4
poetry show       # List installed packages
```

#### Database Issues
```bash
# Check PostgreSQL connection
psql database164 -c "SELECT 1;"
# Verify PGVector extension
psql database164 -c "SELECT * FROM pg_extension WHERE extname='vector';"
```

## 🎯 Next Steps

This Step 2 provides the foundation for:
1. **Real Chat Integration**: Add actual frontend-backend communication
2. **State Management**: Implement React hooks for conversation history  
3. **Enhanced UI**: Build upon the template with interactive features
4. **Production Deployment**: Add authentication, rate limiting, monitoring

## 📄 License

This is an educational project. Use it freely for learning and teaching purposes.

## 🤝 Contributing

This is primarily an educational resource. If you find issues or have suggestions:
1. Create an issue describing the problem
2. Ensure any changes maintain educational simplicity  
3. Test with the target audience (beginner students)

---

**Built with modern technologies for 2025 learning** 🚀

*React 19 • Tailwind CSS v4 • TypeScript 5.9.2 • Python 3.13.3 • FastAPI • LangChain*