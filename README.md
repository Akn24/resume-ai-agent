# Resume AI Customization Agent

An AI-powered agent that analyzes resumes against job descriptions, asks clarifying questions, and customizes resumes to match job requirements.

**Built by**: Ankit Kumar (Flutter Developer learning React/Next.js & LangGraph)

## 🎯 Project Goals

- Learn **LangGraph** for building AI agents
- Learn **React/Next.js** (coming from Angular/Flutter background)
- Build a full-stack AI application with modern architecture

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                       Frontend (Next.js)                     │
│  - React Components (like Angular Components)                │
│  - App Router (like Angular Router)                          │
│  - Server Components + Client Components                     │
└─────────────────┬───────────────────────────────────────────┘
                  │ HTTP/REST API
┌─────────────────┴───────────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  - REST API Endpoints (like Angular Services)                │
│  - Pydantic Models (like TypeScript interfaces)              │
└─────────────────┬───────────────────────────────────────────┘
                  │
┌─────────────────┴───────────────────────────────────────────┐
│                  LangGraph Agent                             │
│  ┌─────────┐      ┌──────────────┐      ┌──────────────┐   │
│  │ ANALYZE │─────▶│   QUESTION   │─────▶│  CUSTOMIZE   │   │
│  └─────────┘      └──────────────┘      └──────────────┘   │
│  State Management (like BLoC/Riverpod in Flutter)           │
└─────────────────┬───────────────────────────────────────────┘
                  │
              ┌───┴────┐
              │ Claude │
              │  API   │
              └────────┘
```

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern Python web framework (like NestJS for Node)
- **LangGraph**: State machine framework for AI agents
- **LangChain**: LLM orchestration framework
- **OpenAI API**: GPT-4o for intelligent resume analysis
- **Pydantic**: Data validation (like class-validator in Angular)

### Frontend (Coming Soon)
- **Next.js 14**: React framework with App Router
- **React**: Component-based UI (similar to Angular components)
- **TypeScript**: Type safety
- **Tailwind CSS**: Utility-first CSS

## 📦 What's Built So Far

### ✅ Backend Complete
- [x] FastAPI application structure
- [x] LangGraph agent with 3-node workflow
- [x] Pydantic models for type safety
- [x] REST API endpoints:
  - `POST /api/v1/agent/start` - Start analysis
  - `POST /api/v1/agent/questions` - Get questions
  - `POST /api/v1/agent/customize` - Customize resume
  - `GET /api/v1/agent/status/{session_id}` - Check status

### 🔨 Next Steps
- [ ] Frontend Next.js application
- [ ] PDF/DOCX resume parsing
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] Authentication (optional)

## 🚀 Getting Started

### Prerequisites

- **Python 3.9+**
- **Node.js 18+** (for frontend, coming soon)
- **OpenAI API Key** ([Get one here](https://platform.openai.com/api-keys))

### Backend Setup

1. **Clone the repository**
```bash
cd resume-ai-agent
```

2. **Create Python virtual environment**
```bash
cd backend
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```env
OPENAI_API_KEY=your_api_key_here
```

5. **Run the backend server**
```bash
# Make sure you're in the backend directory with venv activated
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### Testing the API

You can test the API using the interactive docs at `http://localhost:8000/docs` or use curl:

```bash
# Start agent and analyze resume
curl -X POST "http://localhost:8000/api/v1/agent/start" \
  -H "Content-Type: application/json" \
  -d '{
    "job_description": "We are looking for a Senior Flutter Developer with 3+ years of experience in building mobile applications using Flutter, Dart, and state management solutions like Riverpod or BLoC.",
    "resume_text": "Ankit Kumar\nFlutter Developer\n\n3+ years of experience building mobile applications with Flutter and Dart. Expert in MVVM architecture, Clean Architecture, and state management with Riverpod and BLoC. Experience with Angular and AWS services."
  }'

# Get questions (use session_id from previous response)
curl -X POST "http://localhost:8000/api/v1/agent/questions" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id-here"
  }'

# Customize resume (provide answers)
curl -X POST "http://localhost:8000/api/v1/agent/customize" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id-here",
    "answers": [
      {
        "question_id": "q1",
        "answer": "Yes, I led a team of 4 developers on a payment integration project"
      }
    ]
  }'
```

## 📚 Learning Resources

### For Angular Developers Learning React/Next.js
- **Components**: React components are like Angular components, but simpler (no decorators)
- **Props**: Like `@Input()` in Angular
- **State**: Like component properties, but with `useState()` hook
- **App Router**: Like Angular Router, but file-system based
- **Server Components**: New paradigm - components that run on server

### For Flutter Developers Learning LangGraph
- **StateGraph**: Like a state machine (similar to `state_machine` package)
- **Nodes**: Like BLoC event handlers
- **State**: Like your state class in BLoC/Riverpod
- **Edges**: Define valid state transitions

## 📂 Project Structure

```
resume-ai-agent/
├── backend/
│   ├── app/
│   │   ├── agent/              # LangGraph agent
│   │   │   ├── __init__.py
│   │   │   └── graph.py        # Agent state machine
│   │   ├── api/
│   │   │   ├── endpoints/      # API route handlers
│   │   │   │   ├── agent.py    # Agent endpoints
│   │   │   │   └── resume.py   # Resume endpoints
│   │   │   └── __init__.py
│   │   ├── models/
│   │   │   ├── schemas.py      # Pydantic models
│   │   │   └── __init__.py
│   │   └── main.py             # FastAPI app
│   ├── requirements.txt
│   └── .env.example
├── frontend/                    # Coming soon
└── README.md
```

## 🔍 Understanding the Agent Flow

The LangGraph agent follows this workflow:

```
1. ANALYZE
   ↓
   - User provides job description + resume
   - Agent analyzes gaps and matches
   - Calculates match score

2. GENERATE_QUESTIONS
   ↓
   - Agent generates 3-5 clarifying questions
   - Questions target high-priority gaps
   - Returns questions to user

3. WAIT (Pause)
   ↓
   - User answers questions

4. CUSTOMIZE
   ↓
   - Agent customizes resume based on answers
   - Maintains authenticity
   - Returns customized resume + change summary
```

**Key Concept**: Unlike traditional APIs, the agent maintains state across requests. Each session has its own state that evolves through the workflow.

## 🎓 Concepts for Flutter/Angular Developers

### FastAPI vs Angular
- **Routes**: `@router.post()` = `@Post()` in NestJS
- **Dependency Injection**: FastAPI has DI similar to Angular
- **Pydantic Models**: Like TypeScript interfaces with runtime validation
- **Middleware**: Like Angular HTTP interceptors

### LangGraph vs BLoC/Riverpod
- **StateGraph**: Container for your state machine
- **Nodes**: Event handlers (like `on<Event>` in BLoC)
- **State**: Shared state (like BLoC state class)
- **Edges**: Valid state transitions
- **compile()**: Builds the state machine

### Key Differences
- **Python vs TypeScript/Dart**: Python is dynamically typed (use type hints!)
- **FastAPI is async**: Similar to async/await in Dart/TypeScript
- **LangGraph is declarative**: Define the graph, it handles execution

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome!

## 📝 License

MIT

---

**Next Up**: Building the Next.js frontend! Stay tuned...
