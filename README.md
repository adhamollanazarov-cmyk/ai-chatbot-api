# 🤖 AI Chatbot API

OpenAI-powered conversational backend with full session history, built with **FastAPI** and **PostgreSQL**.

## Tech Stack
- **Python 3.11+**
- **FastAPI** — web framework
- **PostgreSQL** — stores sessions & message history
- **SQLAlchemy** — ORM
- **OpenAI API** — GPT-3.5-turbo for responses

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/chat` | Send message, get AI reply |
| GET | `/history/{session_id}` | Get full conversation history |
| DELETE | `/reset/{session_id}` | Clear session history |
| GET | `/sessions` | List all sessions |

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Get OpenAI API key
Go to [platform.openai.com](https://platform.openai.com) → API Keys → Create new key

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env with your keys
```

### 4. Create PostgreSQL database
```sql
CREATE DATABASE chatbot_db;
```

### 5. Run the server
```bash
uvicorn main:app --reload
```

### 6. Open API docs
Visit: [http://localhost:8000/docs](http://localhost:8000/docs)

## Example Usage

### Start a conversation
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello! What is Python?", "session_id": "user-1"}'
```

### Get conversation history
```bash
curl http://localhost:8000/history/user-1
```

### Reset session
```bash
curl -X DELETE http://localhost:8000/reset/user-1
```

## Example Response
```json
{
  "session_id": "user-1",
  "message": "Hello! What is Python?",
  "reply": "Python is a high-level, interpreted programming language known for its simplicity and readability..."
}
```
