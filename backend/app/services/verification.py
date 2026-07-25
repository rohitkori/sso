import random
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.crud.user import create_user, ensure_user_email_exists
from app.models import VerificationCode
from app.schemas import UserSchema
from app.services.email import send_verification_code


def generate_verification_code():
    verification_code = ""
    for i in range(6):
        verification_code += str(random.randint(0, 9))
    return verification_code


def create_user_with_verification(db: Session, user: UserSchema):
    user = create_user(db, user)
    create_and_send_verification_code(db, user.email)
    return user


def create_and_send_verification_code(db: Session, email: str):
    verification_code = generate_verification_code()
    verification_code = VerificationCode(
        email=email,
        code=verification_code,
        code_expiry=datetime.now() + timedelta(minutes=15),
        is_verified=False,
    )
    db.add(verification_code)
    db.commit()

    send_verification_code(email, verification_code.code)
    return verification_code


def resend_verification_code(db: Session, email: str):
    user = ensure_user_email_exists(email)
    create_and_send_verification_code(db, email)
    return user
