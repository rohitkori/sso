import random
import re
from datetime import datetime, timedelta

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    roll_no = Column(String(11), unique=True)
    first_name = Column(String(20))
    last_name = Column(String(20))
    email = Column(String(50), unique=True, index=True)
    password = Column(String(100))
    phone_number = Column(String(10))
    is_verified = Column(Boolean, default=False)

    def validate_email(self):
        if not re.match(r"^[^@]+@iitj\.ac\.in$", self.email):
            raise ValueError("Invalid email format")
        return True

    def validate_phone_number(self):
        if not re.match(r"^[6-9]\d{9}$", self.phone_number):
            raise ValueError("Invalid phone number format")
        return True

    def validate_password(self):
        if len(self.password) < 8:
            raise ValueError("Password must be at least 8 characters long")
        if not any(char.isdigit() for char in self.password):
            raise ValueError("Password must contain at least one number")
        if not any(char.isupper() for char in self.password):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(char.islower() for char in self.password):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(not char.isalnum() for char in self.password):
            raise ValueError("Password must contain at least one special character")
        return True


class VerificationCode(Base):
    __tablename__ = "verification_codes"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(50), ForeignKey("users.email"), nullable=False)
    code = Column(String(6), nullable=False)
    code_expiry = Column(DateTime, nullable=False)
    is_verified = Column(Boolean, default=False)


class UserSession(Base):
    __tablename__ = "user_sessions"

    session_id = Column(String(6), primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    session_expiry = Column(DateTime, nullable=False)
    last_activity = Column(DateTime, nullable=False)
    session_created = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.session_id:
            self.session_id = str(random.randint(100000, 999999))
            self.session_created = datetime.now()
            self.session_expiry = datetime.now() + timedelta(minutes=15)
            self.last_activity = datetime.now()
            self.is_active = True
