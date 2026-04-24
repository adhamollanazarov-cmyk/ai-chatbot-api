from sqlalchemy.orm import Session as DBSession
import models
import uuid


def get_or_create_session(db: DBSession, session_id: str):
    session = db.query(models.Session).filter(
        models.Session.session_id == session_id
    ).first()
    if not session:
        session = models.Session(session_id=session_id)
        db.add(session)
        db.commit()
        db.refresh(session)
    return session


def get_session(db: DBSession, session_id: str):
    return db.query(models.Session).filter(
        models.Session.session_id == session_id
    ).first()


def get_all_sessions(db: DBSession):
    return db.query(models.Session).order_by(models.Session.created_at.desc()).all()


def save_message(db: DBSession, session_id: int, role: str, content: str):
    message = models.Message(session_id=session_id, role=role, content=content)
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


def get_messages(db: DBSession, session_id: int):
    return (
        db.query(models.Message)
        .filter(models.Message.session_id == session_id)
        .order_by(models.Message.created_at.asc())
        .all()
    )


def clear_messages(db: DBSession, session_id: int):
    db.query(models.Message).filter(models.Message.session_id == session_id).delete()
    db.commit()
