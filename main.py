from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db, engine
import models, schemas, crud
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Chatbot API",
    description="OpenAI-powered conversational backend with session history",
    version="1.0.0"
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a helpful, friendly, and concise assistant. 
Answer clearly and directly. If you don't know something, say so honestly."""


@app.get("/")
def root():
    return {"message": "AI Chatbot API is running", "docs": "/docs"}


@app.post("/chat", response_model=schemas.ChatResponse)
def chat(request: schemas.ChatRequest, db: Session = Depends(get_db)):
    """Send a message and get an AI response. Uses session history for context."""

    # Get or create session
    session = crud.get_or_create_session(db, request.session_id)

    # Load previous messages for context
    history = crud.get_messages(db, session.id)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for msg in history[-10:]:  # Last 10 messages for context window
        messages.append({"role": msg.role, "content": msg.content})
    messages.append({"role": "user", "content": request.message})

    # Call OpenAI
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
)
        reply = response.choices[0].message.content
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"OpenAI error: {str(e)}")

    # Save both messages to DB
    crud.save_message(db, session.id, role="user", content=request.message)
    crud.save_message(db, session.id, role="assistant", content=reply)

    return schemas.ChatResponse(
        session_id=session.session_id,
        message=request.message,
        reply=reply
    )


@app.get("/history/{session_id}", response_model=list[schemas.MessageResponse])
def get_history(session_id: str, db: Session = Depends(get_db)):
    """Get full conversation history for a session."""
    session = crud.get_session(db, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return crud.get_messages(db, session.id)


@app.delete("/reset/{session_id}")
def reset_session(session_id: str, db: Session = Depends(get_db)):
    """Clear conversation history for a session."""
    session = crud.get_session(db, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    crud.clear_messages(db, session.id)
    return {"message": f"Session '{session_id}' has been reset"}


@app.get("/sessions", response_model=list[schemas.SessionResponse])
def list_sessions(db: Session = Depends(get_db)):
    """List all active sessions."""
    return crud.get_all_sessions(db)
