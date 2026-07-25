import random
from datetime import datetime, timedelta

from fastapi import Request

from app.models import UserSession


def create_session(db, email: str):
    session_id = str(random.randint(100000, 999999))
    session = UserSession(
        email=email,
        session_id=session_id,
        session_created=datetime.now(),
        session_expiry=datetime.now() + timedelta(minutes=15),
        last_activity=datetime.now(),
    )
    db.add(session)
    db.commit()

    return session_id


def verify_session(db, request: Request):
    session_id = request.headers.get("session_id")
    print("session_id:", session_id)
    if not session_id:
        return False

    session = db.query(UserSession).filter(UserSession.session_id == session_id).first()
    if not session or session.session_expiry < datetime.now() or not session.is_active:
        return False
    return True
