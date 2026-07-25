from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer
from sqlalchemy.sql.schema import PrimaryKeyConstraint

from app.db.base import Base


class UserConsent(Base):
    __tablename__ = "user_consents"

    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True, index=True)
    service_provider_id = Column(Integer, ForeignKey("service_providers.id"), primary_key=True, index=True)
    scope_id = Column(Integer, ForeignKey("scopes.id"), primary_key=True, index=True)
    consent_time = Column(DateTime, default=datetime.now())

    __table_args__ = (
        PrimaryKeyConstraint("user_id", "service_provider_id", "scope_id"),
    )
