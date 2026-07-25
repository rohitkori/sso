from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql.schema import PrimaryKeyConstraint

from app.db.base import Base


class Scope(Base):
    __tablename__ = "scopes"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    scope = Column(String(50), nullable=False)
    description = Column(String(100), nullable=True)

    service_providers = relationship("ServiceProvider", secondary="client_scopes", back_populates="scopes")


class ClientScope(Base):
    __tablename__ = "client_scopes"

    service_provider_id = Column(Integer, ForeignKey("service_providers.id"), primary_key=True, index=True)
    scope_id = Column(Integer, ForeignKey("scopes.id"), primary_key=True, index=True)

    __table_args__ = (
        PrimaryKeyConstraint("service_provider_id", "scope_id"),
    )
