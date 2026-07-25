import random
import string
from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.db.base import Base


class ServiceProvider(Base):
    __tablename__ = "service_providers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    developer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    client_id = Column(String(50), unique=True)
    client_secret = Column(String(100), unique=True)
    name = Column(String(100))
    redirect_url = Column(String(200))
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now())

    scopes = relationship("Scope", secondary="client_scopes", back_populates="service_providers")

    def __init__(self, session=None, **kwargs):
        super().__init__(**kwargs)
        if not self.client_id:
            self.client_id = "".join(random.choices(string.ascii_lowercase + string.digits, k=12))

            session = kwargs.get("session")
            if session:
                while session.query(self.__class__).filter_by(client_id=self.client_id).first() is not None:
                    self.client_id = "".join(random.choices(string.ascii_lowercase + string.digits, k=12))

        if not self.client_secret:
            self.client_secret = "".join(random.choices(string.ascii_lowercase + string.digits, k=20))

            session = kwargs.get("session")
            if session:
                while session.query(self.__class__).filter_by(client_secret=self.client_secret).first() is not None:
                    self.client_secret = "".join(random.choices(string.ascii_lowercase + string.digits, k=20))
